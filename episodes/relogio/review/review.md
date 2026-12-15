# Revisão independente — "Um relógio que te vira alienígena?" (`out.mp4`)

Entrada medida com ffprobe: **120,000 s, 30 fps (3.600 quadros), 1080x1920**, áudio 48 kHz estéreo. Todos os tempos abaixo são **tempo de vídeo**. Quadros de evidência: `review/frames/tNNNN.Ns.png` (extração exata a cada 15 quadros); contact sheets em `review/sheets/`; capítulos em `review/chapters.json`; eventos em `review/events_video_time.json`; sincronia em `review/sync.json`; leitura em `review/reading_time.json`; HUD esperado em `review/hud_expected.json`; loudness/onsets em `review/loudness.json` e `review/onsets.json`. `flow.js` = `timeline.js` (STRETCH = 8/3).

Medições de áudio: integrado −14,7 LUFS, LRA 2,6 LU, true peak −0,7 dBTP, pico de amostra −0,82 dBFS, 0 amostras clipadas.

---

## 1) Veredito: **FAIL**

Motivos (cada um basta para FAIL pelas regras):
1. **Número errado:** "+80 A +170 °C — VOCÊ COZINHARIA" (74,7–82,7 s) é um ΔT ingênuo; o corpo para em 100 °C e a energia restante ferve água (2 a 10 kg). +80 °C já leva 37 °C a 117 °C, fisicamente impossível sem ebulição.
2. **Capítulo mal compreendido na visualização a frio:** no capítulo 3 (40–64 s) o contador "KW (NO MÍNIMO)" cai de 20.000 para 313 e o espectador não entende por quê (`cold.md`, cap. 3); no capítulo 2 o caminho bateria → placa → antena → corpo não foi percebido (os componentes não aparecem).
3. **O veredito não decorre inteiramente do que foi mostrado:** depois do "NÃO · FALTA ~3.000X" surge (109,3 s) "+140 KG VIA E = MC² = 200 MIL HIROSHIMAS", que mostra uma lacuna ~10¹⁵ vezes maior e contradiz a magnitude do veredito; os 10,6 kg de proteína do cálculo nunca são ligados aos +140 kg do gigante.

---

## 2) Notas (1–5)

| Critério | Nota | Justificativa |
|---|---|---|
| A) Conciso | 3 | Um capítulo por pergunta, mas "7.800 J" aparece 4 vezes em 18 s, "20 A 36 MJ EM 1 S" aparece duas vezes ao mesmo tempo (65–75 s) e há ~60 s de telas paradas; o mesmo argumento cabe em ~80 s. |
| B) Fluido | 3 | A cadeia bateria → célula → calor → lacuna → veredito encadeia e todos os textos passam no tempo de leitura, mas há 8 trechos >3 s sem novidade (12 s no cap. 5), 3 textos novos no mesmo segundo em 65,3 s e 84,0 s e a câmera perde o objeto em 41,5–42,6 s. |
| C) Fácil de entender | 2 | Bateria/placa/antena não são visíveis (rótulos apontam para o mostrador opaco), o contador kW e a câmera lenta nunca são explicados, e "ATP", "aminoácido" e "escala log" aparecem sem equivalente simples. |
| D) Correto e detalhado | 2 | Quase todas as entradas conferem com as fontes, mas a temperatura ignora a ebulição, "37 trilhões de células" inclui ~26 trilhões de hemácias sem DNA, os 10,6 kg cobrem só a proteína existente (não os +140 kg) e "~3.000X" não bate com as barras (20.000 ÷ 7,8 = 2.564). |
| E) Animação faz sentido | 2 | O HUD bate exatamente com 20.000/fator e o áudio está sincronizado, mas a transformação "em 1 segundo" dura 2,67 s com o rótulo "REAL", marcadores caem dentro de outros rótulos, a linha da mitocôndria sai da tela cruzando a caixa, o calor é invisível (vermelho sobre camisa coral) e a cabeça fica cortada no cap. 4. |
| F) Prende a atenção | 3 | Há renovação a cada ≤13,4 s, mas os caps. 4–6 têm a mesma estrutura estática, a pergunta de abertura não volta com o sujeito, e uma informação nova importante (E=mc²) chega depois do veredito. |

---

## 3) Tabela de problemas (ordenada por gravidade)

| # | Tempo | Critério | O que está errado | Quadro de evidência | Correção |
|---|---|---|---|---|---|
| B1 | 74,7–82,7 s | D | "= +80 A +170 °C / VOCÊ COZINHARIA": ΔT = E/(m·c) sem mudança de fase. De 37 °C a 100 °C bastam 13,1–15,3 MJ (70 kg × 2,98–3,47 kJ/kg·°C × 63 °C); o resto (4,9–23,3 MJ) ferve 2,2–10,3 kg de água (2.260 kJ/kg). O corpo não chega a +80 °C nem a +170 °C. | t0075.0s | `INFOS[4].lines` → `['O CORPO CHEGA A 100 °C', 'E FERVE 2 A 10 KG DE ÁGUA']`; atualizar a linha "Calor" do storyboard. |
| B2 | 40,0–64,0 s (e 0–120 s) | C/E | O contador cai 20.000 → 5.000 → 625 → 313 com "4X/32X/64X MAIS LENTO", mas nada diz que o número é a potência real dividida pela lentidão; a unidade "KW (NO MÍNIMO)" sugere um valor físico fixo. O espectador a frio não entendeu (cold.md, cap. 3); desde 0 s o 20.000 kW aparece sem dizer o que mede. | t0043.0s, t0052.0s, t0000.0s | Adicionar `INFOS` `{ t0: 16.0, t1: 17.5, lines: ['4X MAIS LENTO:', '20.000 ÷ 4 = 5.000 KW'] }` (vídeo 42,7–46,7 s) e trocar `HUD.unit` para `'KW MÍN. P/ MUDAR'`. |
| B3 | 109,3–120,0 s | C/D/F | O twist "ALIEN 3X MAIS PESADO? +140 KG VIA E = MC² = 200 MIL HIROSHIMAS" entra 6,7 s depois do "NÃO" e ocupa os 10,7 s finais: informação nova depois do veredito, e com lacuna (1,26×10¹⁹ J ÷ 7,8 kJ ≈ 1,6×10¹⁵ x) que contradiz "FALTA ~3.000X". Além disso, cobre a cabeça do personagem. | t0110.0s, t0119.5s | Mover o twist para o cap. 5: `INFOS[5]` → `{ t0: 35.5, t1: 38.0, lines: ['E OS +140 KG?', 'CRIAR MASSA (E = MC²)', '= 200 MIL HIROSHIMAS'], pos: [6, 420] }` (vídeo 94,7–101,3 s); `VERDICT.lines[0]` → `'FALTA 3.000X OU MAIS'`; encurtar o fim: `DURATION: 42`, `CHAPTERS[5].t1: 42`, `VERDICT.t1: 42`, `CAMERA` último segmento `[38, 42, …]`, `MUSIC.LAYERS` com 45 → 42 (vídeo final 112 s). |
| M1 | 25,3–40,0 s | C/E | O relógio é visto de cima: o mostrador e o domo opacos escondem bateria, placa e antena (`models.js` 61–68 os põe abaixo do mostrador). Rótulos e partículas amarelas correm sobre o mostrador; nenhum componente pode ser identificado. Os marcadores de âncora caem dentro de outros rótulos ("P■ACA", "BATE■RIA"). | t0029.0s, t0034.0s | Em `buildWatch()` guardar `R.face = [domo, mostrador, índices, hands, anel]`; em `Mechanism.update()` deixar `R.face` invisível para `t` em [9,0, 15,0). Em `hud.js callout()` acrescentar a `protect` uma caixa 9×9 em volta de **cada** âncora ativa (labels + nodes), não só a própria. |
| M2 | 64,0–82,7 s | E/C | Storyboard pede "corpo inteiro, nuvens de calor": a câmera corta a cabeça o capítulo inteiro, e o brilho de calor de `fx.js` (pontilhado vermelho, densidade ≤22%) some sobre a camisa coral. Nada mostra o calor. | t0070.0s, t0078.0s | `CAMERA[6]` → `[24, 31, K(0.2, 1.15, 0.0, 4.6, 40, 6), K(0.2, 1.15, 0.0, 4.8, 20, 6)]`; em `fx.js` trocar `k * 0.22` → `k * 0.6` e a cor `RAMPS.red[2]` por um tom que contraste com a camisa (ex. `RAMPS.yellow[4]`); `NODES` body `loss.puffs` 26 → 300. |
| M3 | 6,7–9,3 s | E/D | "EM 1 SEGUNDO: 70 KG > 210 KG" com o HUD em "REAL", mas a transformação (MORPH 2,5–3,5 de história) dura 2,67 s de vídeo. | t0007.0s, t0009.0s | `MORPH = [2.5, 2.875]` (= 1,0 s de vídeo com STRETCH 8/3) e, em `scene.js`, `easeOutBack((t - MORPH[0]) / (MORPH[1] - MORPH[0] + 0.4))`. |
| M4 | 56,0–64,0 s | D/C | "10,6 KG DE PROTEÍNA" aparece sem origem; o espectador esperava 140 kg (70 → 210 kg). Na verdade é só a proteína que a pessoa já tem (15,1% de 70 kg); o custo de criar os +140 kg não entra no cálculo. | t0058.0s | `INFOS[2].lines[0]` → `'REFAZER SUA PROTEÍNA: 10,6 KG'`. |
| M5 | 45,3–56,0 s | D | "REESCREVER EM 37 TRILHÕES DE CÉLULAS": ~70% dessas células são hemácias, sem núcleo nem DNA (Bianconi 2013 / BioNumbers 109716). Células com DNA ≈ 11 trilhões. | t0047.0s | `LABELS` DNA `sub` → `'REESCREVER EM ~11 TRILHÕES DE CÉLULAS'`. |
| M6 | 65,3 s e 84,0 s | B | 3+ textos novos no mesmo segundo: banner 4 + caixa "20 A 36 MJ…" + nó "20 A 36 MJ EM 1 S / QUASE TUDO > CALOR" (65,33 s); banner 5 + painel com título, eixos e rótulos (84,0 s). A razão "~3.000X" (87,7 s) e a gasolina (89,3 s) também caem no mesmo segundo. | t0065.5s, t0084.5s, t0089.5s | `INFOS[3].t0` 24.5 → 25.0; `NODES` body `t0` 24.5 → 25.5; `GAP.t0` 31.5 → 32.0; `GAP.compareT` 33.5 → 34.0. |
| M7 | 53,3–62,7 s; 13,3–19,5 s | E | A linha-guia da MITOCÔNDRIA atravessa a caixa "10,6 KG…" e aponta para fora da tela depois do giro de câmera; a caixa "EM 1 SEGUNDO" cobre a cabeça do gigante, que é o que ela descreve. | t0058.0s, t0013.5s | `LABELS` MITOCÔNDRIA `t1` 23.5 → 21.0; `INFOS[0].pos` = `[6, 420]`. |
| M8 | 53,3 s, 52,0 s, 84,0 s | C | Jargão sem equivalente simples: "ATP", "aminoácido", "ESCALA LOG". Sem saber o que é escala log, as barras (≈4x de altura) contradizem visualmente "3.000X". | t0055.0s, t0089.5s | MITOCÔNDRIA `sub` → `'FAZ ATP, O COMBUSTÍVEL DA CÉLULA'`; `GAP.title` → `'ENERGIA (CADA LINHA = 10X)'`. |
| M9 | 82,7–101,3 s; 105,3–120 s | B/F | Telas estáticas: 89,3–101,3 s (12 s idênticos), 105,3–120 s (14,7 s, com o twist como única novidade). | t0090.0s–t0101.0s (sheet_090-096s, sheet_096-102s) | Resolvido por B3 (twist em 94,7 s e fim em 112 s). |
| m1 | 21,3–40,0 s | A | "7.800 J" dito 4 vezes (rótulo, nó, caixa, barra "7,8 KJ"); o nó não descreve o fluxo. | t0034.0s | `NODES` watchN `rows` → `[['BATERIA > PLACA > ANTENA','elec'],['SINAL > CORPO','elec']]`; BATERIA `sub` → `'~2,2 WH'`. |
| m2 | 65,3–74,7 s | A | "20 A 36 MJ EM 1 S" aparece ao mesmo tempo na caixa e no nó do peito. | t0066.0s | Nó body: `rows` → `[['QUASE TUDO > CALOR','heat']]`. |
| m3 | toda a duração | C | Números essenciais em fonte de escala 1 (≈15 px de altura em 1920): "3 M, 210 KG", "~2,2 WH", "37 TRILHÕES", "20 MJ = ~0,6 L DE GASOLINA EM 1 S" (9 palavras, >6). | t0016.0s, t0090.0s | Gasolina em 2 linhas de escala 2 em `drawGap`; ou mover para uma caixa `INFOS`. |
| m4 | 84,0–101,3 s | D | "~3.000X" ao lado das barras 7,8 e 20.000 kJ: 20.000 ÷ 7,8 = 2.564. Dentro da faixa 2.600–4.600 do storyboard, mas não bate com o que está desenhado. | t0090.0s | `ratioText` → `'~2.600X+'` ou rotular a faixa `'2.600 A 4.600X'`. |
| m5 | 7,8 kJ vs 7.800 J | D | Mesma grandeza em J (cap. 2) e kJ (barra/gráfico), mais Wh; MJ e kW sem conversão mostrada (20 MJ em 1 s = 20.000 kW). | t0032.0s, t0090.0s | Usar só kJ para a bateria (`'~7,8 KJ'`). |
| m6 | 41,3–42,7 s | B | A câmera mergulha no aro do relógio e fica 0,7 s numa tela bege lisa antes do corte para a célula: o objeto se perde. | t0042.0s, t0042.5s | Cortar no mergulho em 15,9 de história em vez de 16,0, ou cross-dissolve. |
| m7 | 0–6,4 s | C | O gancho "PEDE 3.000X A BATERIA" não diz de qual bateria; o relógio é minúsculo no pulso até ~6 s; a legenda "LUZ" aparece antes de existir qualquer luz. | t0001.5s | `TITLE.sub` → `'PEDE 3.000X A BATERIA DELE'`; `legendAt` sem 'light' antes da 2,4. |
| m8 | 64–120 s | F | Caps. 4, 5 e 6 têm a mesma estrutura (personagem parado, caixa no topo, órbita lenta) e o mesmo ritmo. | sheet_066-072s, sheet_090-096s, sheet_108-114s | Parcialmente resolvido por M2 (calor animado) e B3. |
| m9 | 102,7 s | F | A pergunta de abertura ("relógio… alienígena") nunca volta; "FUNCIONA?" não nomeia o sujeito. | t0103.0s | `CHAPTERS[5].q` → `'O RELÓGIO FUNCIONA?'`. |
| m10 | 0–120 s | E | Marca d'água "@vixenzo" em y≈1.569 px (dentro dos 20% inferiores). | t0060.0s | Subir para y ≤ 1.536 ou aceitar como exceção de marca. |
| m11 | 104,0 s, 105,3 s, 87,7 s | E | Linhas do veredito, razão "~3.000X" e a gasolina não têm evento sonoro próprio (só caem em batidas da música). | sync.json | Adicionar `blip` em `EVENTS` para `VERDICT.lines`, `ratioText` e `compareT`. |

Verificações que **passaram**: tempo de leitura de todos os 31 textos (o mais apertado é "EM 1 SEGUNDO: 70 KG > 210 KG", 6,13 s para 2,83 s necessários); capítulos 6,4 / 14,9 / 18,7 / 24,0 / 18,6 / 18,7 / 18,7 s (mediana 18,7; nenhum >25 s ou >2× a mediana); 43/43 eventos da lista com onset a ≤6 ms; sem clipping; HUD = 20.000/fator nos quadros 41,0 / 43,0 / 49,0 / 52,0 / 64,0 / 64,5 s (12.898, 5.000, 625, 313, 313, 1.165), pílula e barra concordam (`segmentsAt`); fluxos na direção causal (DNA → poro → ribossomo; mitocôndria → ribossomo; ribossomo → cadeia); gráfico log desenhado na proporção correta (7,8 → 0,89 década; 20.000 → 4,30 décadas); nada fora da área segura a não ser a marca d'água; a música acrescenta camadas (21,3 / 40 / 64 / 82,7 s) e tem um rufo antes do veredito, sem loop idêntico por >30 s.

---

## 4) Checagem de fatos

| Afirmação | Valor mostrado | Valor encontrado | Fonte | Situação |
|---|---|---|---|---|
| Bateria de relógio grande | ~2,2 Wh = ~7.800 J | Apple Watch Ultra 2: 564 mAh × ~3,85 V ≈ 2,17 Wh ≈ 7,8 kJ (2,2 Wh exatos = 7.920 J) | [MacRumors/iFixit](https://www.macrumors.com/2023/09/24/apple-watch-ultra-2-and-series-9-teardowns) | Confere |
| Células do corpo | 37 trilhões (DNA reescrito em todas) | 3,72×10¹³, mas ~70% são hemácias (sem DNA) | [BioNumbers 109716 (Bianconi 2013)](https://bionumbers.hms.harvard.edu/bionumber.aspx?id=109716) | Número confere; afirmação "reescrever DNA em 37 tri" **errada** (~11 tri têm DNA) |
| Proteína no corpo | 10,6 kg | 10,6 kg = 15,1% do homem de referência de 70 kg | [BioNumbers 109412 (Wang 2003 / ICRP 23)](https://bionumbers.hms.harvard.edu/bionumber.aspx?id=109412) | Confere (mas é a proteína existente, não a dos +140 kg) |
| ATP por aminoácido | ~5 | 4,2 (4 de tradução + 0,2 de transcrição) a 4,5–5,9 | [BioNumbers 114971](https://bionumbers.hms.harvard.edu/bionumber.aspx?id=114971), [BioNumbers 106158](https://bionumbers.hms.harvard.edu/bionumber.aspx?id=106158) | Confere |
| Energia do ATP na célula | (47–64 kJ/mol, storyboard) | −57 kJ/mol citoplasma; −64 kJ/mol músculo humano em repouso; −46 a −48 E. coli | [BioNumbers 100775](https://bionumbers.hms.harvard.edu/bionumber.aspx?id=100775), [101943](https://bionumbers.hms.harvard.edu/bionumber.aspx?id=101943), [103385](https://bionumbers.hms.harvard.edu/bionumber.aspx?id=103385) | Confere |
| Energia para refazer a proteína | 20 a 36 MJ | 96,4 mol × 4,2 × 47–50 = 19,0–20,2 MJ; 96,4 × 5,9 × 64 = 36,4 MJ | recálculo | Dentro da faixa (o mínimo do storyboard usa 50 em vez de 47) |
| Potência / contador | 20.000 kW (no mínimo) | 20,2 MJ em 1 s = 20,2 MW | recálculo | Confere |
| Lacuna | ~3.000X | 20,2 MJ/7,8 kJ = 2.590; 36,4 MJ/7,8 kJ = 4.670; barras 20.000/7,8 = 2.564 | recálculo | Faixa razoável; não bate com as barras (m4) |
| Calor específico do corpo | (2,98–3,47 kJ/kg·°C) | 2,98 (medido por tecido); 3,47 (valor clássico, não medido) | [Xu et al., Temperature 2023 (PMC10274559)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10274559/) | Confere |
| Aquecimento | +80 a +170 °C | ΔT ingênuo 83–175 °C, mas a água ferve a 100 °C: o corpo para em 100 °C e ferve 2,2–10,3 kg de água (calor latente 2.260 kJ/kg) | recálculo | **Errado** (B1) |
| Equivalente em gasolina | 20 MJ = ~0,6 L em 1 s | 34,2 MJ/L → 0,58 L | [energyeducation.ca](https://energyeducation.ca/encyclopedia/Petrol) | Confere |
| Transformação | 70 → 210 kg em 1 s, 3 m | ficção (criatura original) | storyboard | n/a; a tela mostra 2,67 s em "REAL" (M3) |
| Twist | +140 kg × c² = 200 mil Hiroshimas | 140 × (2,998×10⁸)² = 1,26×10¹⁹ J; Hiroshima 15 kt = 6,3×10¹³ J → 2,0×10⁵ (faixa 13–18 kt → 1,7–2,3×10⁵) | [OSTI 1489669 (Malik, LANL)](https://www.osti.gov/biblio/1489669/) | Confere (mas contradiz "~3.000X", B3) |
| HUD por velocidade | 5.000 / 625 / 313 kW a 4x/32x/64x | 20.000/4 = 5.000; /32 = 625; /64 = 312,5 | recálculo + quadros | Confere |

---

## 5) Linha do tempo

| Cap. | Início | Fim | Duração | Afirmação | Elemento novo que renova o interesse |
|---|---|---|---|---|---|
| 0 Gancho | 0,0 | 6,4 | 6,4 | Um relógio que te vira alien pede 3.000x a bateria | Pergunta + número do gancho (0,0 / 1,3 s) |
| 1 Ficção | 6,4 | 21,3 | 14,9 | Vira gigante de cristal: 70 → 210 kg em 1 s | Transformação (6,7 s); "70 KG > 210 KG" (13,3 s) |
| 2 Fonte | 21,3 | 40,0 | 18,7 | O relógio guarda ~7.800 J | Corte para o close do relógio (21,3 s); "O RELÓGIO GUARDA" (32,0 s) |
| 3 Cadeia | 40,0 | 64,0 | 24,0 | Reescrever DNA + fabricar 10,6 kg de proteína = 20–36 MJ | Câmera lenta + mergulho na célula, mudança de escala (40–42,7 s); 37 trilhões (45,3 s); 20–36 MJ (56,0 s) |
| 4 Custo | 64,0 | 82,7 | 18,6 | Quase tudo vira calor → "+80 a +170 °C" | Volta ao tempo real (64 s); "VOCÊ COZINHARIA" (74,7 s) |
| 5 Lacuna | 82,7 | 101,3 | 18,7 | Pede 20.000 kJ, tem 7,8 kJ → ~3.000x (0,6 L de gasolina/s) | Gráfico (84 s); "~3.000X" (87,7 s); gasolina (89,3 s) |
| 6 Veredito | 101,3 | 120,0 | 18,7 | NÃO: falta ~3.000x e o calor cozinha | Carimbo "NÃO" (102,7 s); twist E=mc² (109,3 s) |

Intervalos entre renovações: o maior é 89,3 → 102,7 s (13,4 s). Nenhum passa de 20 s.

---

## 6) O que um espectador de primeira viagem leva × o que o episódio pretendia

| O que fica (de `cold.md`) | O que o episódio pretendia (storyboard) |
|---|---|
| Na ficção, apertar o relógio transforma uma pessoa de 70 kg num gigante de cristal de 210 kg em um segundo, mas a bateria do relógio só tem ~7.800 J. | Uma pessoa aperta o relógio e em 1 s vira um gigante de 3 m e 210 kg; a fonte é a bateria de ~2,2 Wh = ~7.800 J, que manda um sinal pelo braço até o corpo. |
| Mudar o corpo exigiria fabricar 10,6 kg de proteína com ATP (20 a 36 MJ), quase tudo vira calor e a pessoa "cozinharia" (+80 a +170 °C); não ficou claro de onde vêm os 10,6 kg nem por que o contador de kW caía. | Reescrever o DNA de ~37 trilhões de células e refazer 10,6 kg de proteína a ~5 ATP por aminoácido custa 20–36 MJ em 1 s (20.000 kW); visto em câmera lenta, quase tudo vira calor e o corpo esquentaria +80 a +170 °C. |
| Não funciona: falta ~3.000x de energia e o calor cozinha — mas o final com "200 mil Hiroshimas" parece dizer que falta muito mais. | Não: falta ~3.000x de energia e o calor te cozinharia antes; e, como virada, ganhar 140 kg por E = mc² custaria ~200 mil Hiroshimas. |

Falhas de compreensão (cold × intenção): cap. 2, o fluxo bateria → placa → antena → corpo não foi visto; cap. 3, a câmera lenta e o contador (20.000 ÷ fator) não foram entendidos, e o ramo de calor nos ribossomos não foi percebido; cap. 4, as "nuvens de calor" e o "corpo inteiro" não estão na tela; cap. 6, o twist foi lido como contradição. Retenção: todos os números essenciais foram lembrados, menos o **significado** do contador de 20.000 kW (lembrado como número, sem saber o que medem, até o cap. 4).

---

## 7) Prompt de correção (pronto para colar)

```
Corrija o episódio relogio (timeline.js, scene.js, models.js, fx.js e common/hud.js) aplicando exatamente estas mudanças:

BLOQUEADORES
1. Temperatura (74,7–82,7 s): em INFOS, troque a caixa ['= +80 A +170 °C', 'VOCÊ COZINHARIA'] por ['O CORPO CHEGA A 100 °C', 'E FERVE 2 A 10 KG DE ÁGUA'] (mesmo t0/t1). Na linha "Calor" do storyboard.md, escreva: 13,1–15,3 MJ levam 70 kg de 37 a 100 °C; os 4,9–23,3 MJ restantes fervem 2,2–10,3 kg de água (2.260 kJ/kg).
2. Contador em câmera lenta (40–64 s): acrescente a INFOS { t0: 16.0, t1: 17.5, lines: ['4X MAIS LENTO:', '20.000 ÷ 4 = 5.000 KW'] }. Troque HUD.unit de 'KW (NO MÍNIMO)' para 'KW MÍN. P/ MUDAR'.
3. Twist depois do veredito (109,3–120 s): troque a INFO do E = mc² por { t0: 35.5, t1: 38.0, lines: ['E OS +140 KG?', 'CRIAR MASSA (E = MC²)', '= 200 MIL HIROSHIMAS'], pos: [6, 420] } (dentro do capítulo 5). Troque VERDICT.lines[0] por 'FALTA 3.000X OU MAIS'. Encurte o capítulo 6: DURATION 45 → 42, CHAPTERS[5].t1 45 → 42, VERDICT.t1 45 → 42, último segmento de CAMERA [38, 45, ...] → [38, 42, ...], e em MUSIC.LAYERS troque todo limite 45 por 42 (vídeo final = 112 s).

PROBLEMAS GRANDES
4. Relógio por dentro (25–40 s): em models.js buildWatch(), guarde em R.face o domo de vidro, o mostrador, os 12 índices, o grupo hands e o anel teal. Em scene.js Mechanism.update(), deixe R.face com visible = false para 9.0 <= t < 15.0, para a bateria, a placa e a antena aparecerem. Em common/hud.js callout(), acrescente ao array protect uma caixa 9x9 centrada em cada âncora ativa (todos os LABELS e NODES visíveis em t), não só a do próprio rótulo, para nenhum marcador cair dentro de outro rótulo.
5. Capítulo 4, corpo e calor (64–82,7 s): troque o segmento CAMERA [24, 31, ...] por [24, 31, K(0.2, 1.15, 0.0, 4.6, 40, 6), K(0.2, 1.15, 0.0, 4.8, 20, 6)] (corpo inteiro com a cabeça). Em fx.js troque o fator de densidade k * 0.22 por k * 0.6 e a cor RAMPS.red[2] por RAMPS.yellow[4]. Em NODES body, troque loss.puffs 26 por 300.
6. Transformação em 1 s (6,7–9,3 s): troque MORPH = [2.5, 3.5] por MORPH = [2.5, 2.875]. Em scene.js, troque easeOutBack((t - MORPH[0]) / 1.2) por easeOutBack((t - MORPH[0]) / (MORPH[1] - MORPH[0] + 0.4)) para a escala do gigante não pular.
7. Origem dos 10,6 kg (56–64 s): na INFO de proteína, troque a linha '10,6 KG DE PROTEÍNA' por 'REFAZER SUA PROTEÍNA: 10,6 KG'.
8. Células com DNA (45,3–56 s): no rótulo DNA, troque o sub 'REESCREVER EM 37 TRILHÕES DE CÉLULAS' por 'REESCREVER EM ~11 TRILHÕES DE CÉLULAS' (~70% das 37 trilhões são hemácias sem DNA). Atualize a linha "Células" do storyboard.
9. Textos no mesmo segundo: troque o t0 da INFO ['20 A 36 MJ EM 1 S', 'VIRAM CALOR NO CORPO'] de 24.5 para 25.0; troque o t0 de NODES body de 24.5 para 25.5; troque GAP.t0 de 31.5 para 32.0 e GAP.compareT de 33.5 para 34.0.
10. Mitocôndria e gigante cobertos: troque o t1 do rótulo MITOCÔNDRIA de 23.5 para 21.0. Na INFO ['EM 1 SEGUNDO:', '70 KG > 210 KG'] acrescente pos: [6, 420].
11. Jargão: troque o sub da MITOCÔNDRIA 'FORNECE O ATP' por 'FAZ ATP, O COMBUSTÍVEL DA CÉLULA' e GAP.title 'ENERGIA (ESCALA LOG)' por 'ENERGIA (CADA LINHA = 10X)'.

Change nothing else. Re-render and report.
```
