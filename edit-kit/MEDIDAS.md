# O kit ajuda mesmo? Medidas de 25/12/2026

Máquina: 4 núcleos, 15 GB, sem placa de vídeo. Tokens lidos do registro da sessão (`mede_tokens.py`); render medido com `mede_render.py`.

## Tokens por vídeo

| Vídeo | Como | Duração | Cenas novas | Rodadas | Tokens escritos | Texto novo lido |
|---|---|---|---|---|---|---|
| DeLorean curto | à mão | 14 s | 11 | 43 | 71.387 | 279.318 |
| DeLorean explicado | à mão | 93 s | 16 | 13 | 48.568 | 121.610 |
| Interestelar | kit | 84 s | 10 | 6 | 15.666 | 33.994 |
| Marte | kit | 86 s | 12 | 2 | 12.918 | 15.273 |

Do DeLorean explicado para a média dos dois com o kit: **71% menos tokens escritos** e **80% menos texto novo lido**.

O que pesa agora é desenhar cena: em Marte, `cenas.py` tem 12,4 KB e o roteiro inteiro, 2,6 KB. Vídeo que reaproveita cena sai bem mais barato, e por isso toda cena nova entra no catálogo (`usa:`).

**Limites desta conta**
- São só dois vídeos com o kit, feitos na mesma sessão que o criou, já conhecendo o código. Sessão nova ainda lê o `LEIA.md` e o catálogo.
- Os roteiros já estavam aprovados e pesquisados. Pesquisa e roteiro não entram.
- Parte do custo à mão era ferramenta (texto, som, montagem) que serviria para o vídeo seguinte.
- O DeLorean explicado foi medido até a prévia, e os outros até as cenas prontas. Consertos do kit feitos no meio do Interestelar estão contados nele.
- Criar o kit também custou tokens, que não estão na tabela.

## Render: 80 quadros iguais em cada configuração

| Configuração | Quadros por segundo | Ganho |
|---|---|---|
| EffectCraft 0.26.0 oficial, como estava | 4,88 | 1,00x |
| + guardar a memória no processo | 5,83 | 1,20x |
| + sair em imagem e comprimir uma vez só | 6,63 | 1,36x |
| + Brilho rápido (`motor/brilho-rapido.patch`) | 8,65 | **1,77x** |

- **Memória:** o programa pedia e devolvia blocos de 33 MB a cada quadro. Bastou configurar, sem mexer no código.
- **Brilho rápido:** o borrão largo é calculado em 1/4 do tamanho. Diferença média de até 0,09 em 255 nos 4 quadros comparados (máximo 10).
- Medida isolada enganou: sozinho, um quadro caiu de 185 para 76 ms com o ajuste de memória, mas no render real o ganho foi de 20%.
