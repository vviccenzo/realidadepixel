# edit-kit: vídeos em estilo edit

Um vídeo novo é **um texto** (`roteiro.txt`) e, se precisar, **cenas novas** (`cenas.py`). Voz, legenda, cartões, câmera, zoom, trilha, efeitos, efeitos de imagem e conferência saem sozinhos. Números medidos: [MEDIDAS.md](MEDIDAS.md).

## No Windows
1. Abra `instalar.bat` uma vez. Ele prepara o Python, as bibliotecas e o ffmpeg, e testa a placa de vídeo.
2. Abra `gerar.bat` para o menu, ou **arraste um `roteiro.txt`** para cima dele. O vídeo pronto sai em `prontos/`.

O vídeo é gravado pela placa NVIDIA se ela responder ao ffmpeg; senão, pelo processador. Roda um vídeo por vez, com prioridade baixa. **Ainda não foi testado num Windows de verdade nem com placa de vídeo.** Se a placa falhar: `set CODIFICADOR=libx264`. Para usar menos o computador: `set PROCESSOS=4`.

## Na linha de comando
```bash
./instala.sh                                  # uma vez (Linux)
python3 gerar.py                              # o mesmo menu; ou: gerar.py roteiro.txt | todos | testar
python3 edit.py cenas cat.png                 # catálogo das cenas prontas
python3 edit.py novo marte                    # cria ep/marte
python3 edit.py marte rascunho s.png          # 1 quadro por plano + direção: acerte tudo aqui
python3 edit.py marte rascunho s.png prato    # só os planos dessa cena
python3 edit.py marte folha s.png 3.5 12      # quadros prontos nesses segundos, com texto e efeitos
python3 edit.py lote marte outro              # finais 1080x1920, um depois do outro
```

## Pôr o @ depois
`python3 edit.py marca jogos` põe o @ em todos os finais daquele canal, sem refazer cena, voz ou legenda, e grava em `prontos/`. O original limpo fica guardado. Também aceita arquivos: `edit.py marca @nome video.mp4`. Medido: 35 s para um vídeo de 86 s.

## Fila
O que já foi refeito e o que falta: [FILA.md](FILA.md).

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
| cenas | várias dividem a frase; `nome@palavra` entra nessa palavra; `nome+4` começa no segundo 4 da cena; `nome~` termina no começo dela (para o loop); vazio continua a anterior; `(motivo)` libera cena sem relação com a fala; `rosto(duvida)` precisa de `duvida`, `surpresa`, `riso` ou `serio` |
| câmera | parada se nada for dito; `nome>` aproxima; `nome<` afasta; `nome#ponto` fecha num ponto da cena; `nome#a>b` vai de um ao outro; `nome!` soco com tremida |
| som | `&carimbo@palavra` (`carimbo certo motor fogo raio`); `%0` a `%3` energia da música |
| cartão | ` / ` separa linhas; `*` marca a grande; `{60}` conta até o número; `@palavra` entra nela; ` ; ` separa cartões; `barras: A=100=100%, B=1=1%`; `tabela: AQUI=1={} ANO, LÁ=30={} ANOS \| rodapé` |
| `= TÍTULO cor` | abre capítulo: transição, cor, respiro na música e cartão "PARTE N" |
| `usa: marte interestelar` | libera as cenas desses episódios |
| `canal: jogos` | usa o @ desse canal em `canais.json`; vazio = vídeo limpo |
| `sem brilho: cena` | desliga o brilho em cenas muito claras |

## Cena nova
```python
from cenas_doc import *
@cena('#58b8ff',(135,250,116),'planta batata estufa',folha=(80,300,180))
def minha(u,m):
    img=rua(u); chao(img,u); remo(img,breathe(IDLE,q12(u)),90,346,1.5)
    if m('batata')>0: batata(img,180,320,14,0)      # aparece quando a voz diz "batata"
    return img
```
`@cena(cor de destaque, (centro x, y, zoom mínimo 110), palavras que ela mostra, pontos para a câmera)`. `m` é opcional: segundos desde que a voz disse a palavra, negativo antes. `u` é o tempo em segundos e a arte tem 270x480. Assunto entre y 165 e 330 e x 25 a 245: acima fica o cartão, abaixo a legenda. Fora de estufa ou nave, o personagem precisa de capacete.

Peças prontas (`from pecas import *`): pedra, bloco, gema, picareta, martelo, estilhaço, fagulha, girar desenho. Para o canal de jogos: `from jogo import *` (visão de trás: pátio, cavaleiro, chefe, placar) e `from jogo2d import *` (visão de lado: caverna, espinhos, escudeiro, placar).

## Direção
Regras e fontes: [direcao-de-cena.md](../conhecimento/producao/direcao-de-cena.md). Em resumo: a imagem mostra o que a frase diz, pergunta mostra a coisa perguntada, câmera parada é o normal, rosto só com emoção. O rascunho e o final reprovam o que fugir disso, com a linha do roteiro.

## O que a conferência reprova
Cena sem relação com a fala, rosto sem motivo, plano com menos de 0,7 s, mais de 5 socos de câmera. Mais de 3 flashes por segundo, 25% da tela piscando, volume fora de -14 LUFS, pico acima de -1 dB, tela preta, trecho parado, fim que não emenda no começo, ritmo de quadros irregular, texto largo demais. Cartão curto e legenda rápida viram aviso. O teste de flash é uma aproximação nossa, não um laudo oficial.

## Continua manual
Aprovar o roteiro, conferir cada fato duas vezes em sites diferentes, desenhar cena nova, ouvir o resultado e publicar.

## EffectCraft (opcional)
O vídeo sai do `direto.py`, que faz os mesmos efeitos na memória. Para mexer à mão no editor: `python3 edit.py NOME editor` gera o projeto `.ecproj`, e `final --effectcraft` renderiza por ele. `./instala.sh editor` baixa a versão oficial e `motor/compila.sh` compila a nossa, mais rápida. EffectCraft: MIT ou Apache-2.0.
