# edit-kit: vídeos em estilo edit

Um vídeo novo é **um texto** (`roteiro.txt`) e, se precisar, **cenas novas** (`cenas.py`). Voz, legenda, cartões, câmera, zoom, trilha, efeitos, montagem no EffectCraft e conferência saem sozinhos. Números medidos: [MEDIDAS.md](MEDIDAS.md).

```bash
./instala.sh                                  # uma vez
python3 edit.py cenas cat.png                 # catálogo das cenas prontas
python3 edit.py novo marte                    # cria ep/marte
python3 edit.py marte rascunho s.png          # 1 quadro por plano, em segundos: acerte tudo aqui
python3 edit.py marte rascunho s.png prato    # só os planos dessa cena
python3 edit.py marte previa                  # vídeo pequeno + conferência
python3 edit.py lote marte outro              # finais 1080x1920, um depois do outro
```

## roteiro.txt
Uma linha por frase: `fala :: cenas :: cartão`
```
= O FRIO azul
Em Marte, faz uns [60|sessenta] graus negativos, em média. :: marte+4 :: -{60} °C / EM MÉDIA @sessenta
Na rua, a planta congela. :: congela! :: *CONGELA
```
| Parte | O que dá para usar |
|---|---|
| fala | `[60\|sessenta]` mostra 60 e fala "sessenta"; `~` no começo esconde a legenda |
| cenas | várias dividem a frase; `nome!` impacto; `nome@palavra` entra nessa palavra; `nome+4` começa no segundo 4 da cena; `nome~` termina no começo dela (para o loop); vazio continua a anterior; `&carimbo@palavra` som (`carimbo certo motor fogo raio`); `%0` a `%3` energia da música |
| cartão | ` / ` separa linhas; `*` marca a grande; `{60}` conta até o número; `@palavra` entra nela; ` ; ` separa cartões; `barras: A=100=100%, B=1=1%`; `tabela: AQUI=1={} ANO, LÁ=30={} ANOS \| rodapé` |
| `= TÍTULO cor` | abre capítulo: transição, cor, respiro na música e cartão "PARTE N" |
| `usa: marte interestelar` | libera as cenas desses episódios |
| `sem brilho: cena` | desliga o brilho em cenas muito claras |

## Cena nova
```python
from cenas_doc import *
@cena('#58b8ff',(135,250,116))            # cor de destaque; centro x, y e zoom (mínimo 110)
def minha(u): img=rua(u); chao(img,u); remo(img,breathe(IDLE,q12(u)),90,346,1.5); return img
```
`u` é o tempo em segundos e a arte tem 270x480. Assunto entre y 165 e 330 e x 25 a 245: acima fica o cartão, abaixo a legenda. Fora de estufa ou nave, o personagem precisa de capacete.

## O que a conferência reprova
Mais de 3 flashes por segundo, 25% da tela piscando, volume fora de -14 LUFS, pico acima de -1 dB, tela preta, trecho parado, fim que não emenda no começo, ritmo de quadros irregular, texto largo demais. Cartão curto e legenda rápida viram aviso. O teste de flash é uma aproximação nossa, não um laudo oficial.

## Continua manual
Aprovar o roteiro, conferir cada fato duas vezes em sites diferentes, desenhar cena nova, ouvir o resultado e publicar.

## EffectCraft modificado (opcional)
`motor/compila.sh` compila a versão com o Brilho mais rápido. Sem ela, o kit usa a oficial, com a mesma cara e mais devagar. O projeto `.ecproj` gerado em `ep/NOME/` abre no editor. EffectCraft: MIT ou Apache-2.0.
