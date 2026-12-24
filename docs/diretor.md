# Diretor: o episódio se monta a partir do roteiro

Código em `episodes-2d/_motor/`. Cada episódio é uma pasta com um arquivo escrito à mão, o `roteiro.txt`. O resto (`cena.py`, `som.txt`, `grafia.json`, `voz/roteiro.txt`) é gerado: **não edite esses arquivos**. Exceção: `ganchos`, `agua`, `kiai`, `soco-luz` e `clones` têm `cena.py` feito à mão.

## Comandos (dentro de `episodes-2d/`)

```
python3 _motor/fabrica.py voz PASTA...                 narração e tempos
python3 _motor/fabrica.py plano PASTA                  o que o diretor decidiu, plano a plano
python3 _motor/fabrica.py folha PASTA saida.png n=28   folha de contato
python3 _motor/fabrica.py testa PASTA                  checagens sem vídeo
python3 _motor/fabrica.py render PASTA                 vídeo, checagens, mixagem, cópia leve e capa
cd PASTA && PYTHONPATH=../_motor python3 ../_motor/vitrine.py objetos|cenarios|poses saida.png   tudo o que ele sabe desenhar
```

## Formato

```
arquivo: nome-do-mp4
titulo: LINHA 1 / OBRA                 (até umas 16 letras por linha)
grafia: UAN=ONE; PÂNCH=PUNCH           (como se fala = como aparece na legenda)
mundo: quarto, cidade                  (cenários padrão)
heroi: careca                          (traje principal)
traje careca: preto2=amarelo, preto=amarelo; capa('branco_'); luvas('vermelho')
cena soma: A SOMA                      (título do capítulo)

# soma #5cd0ff
[@ginasio; heroi:flexao>76; "TODO DIA":acc] Texto falado [+ conta(109500, FLEXÕES)>118,190; !] com marcas no meio.
```

- `[...]` abre um plano novo na palavra seguinte; `[+ ...]` soma ao plano atual. Itens separados por `;`.
- `@cenario`, `ator:pose>x,y*tamanho`, `objeto(argumentos)>x,y*tamanho`; `>a>b` faz andar de a até b.
- `"PAINEL"`, `t"TÍTULO"` (asterisco no fim = cor de destaque), `ok`, `xis`, `!` (tremida, estrondo e pulo do Watt), `~humor`, `$som`.
- Frase sem marca mantém o plano atual; se não houver, o diretor monta um pelas palavras do texto.
- Automático: posição, tamanho, entrada, sombra, sons, ponteiro, selos, carimbo do veredito.
- `numero(...)` e legendas: "dois mil, trezentos e quatro" vira 2.304; "milhões de pelinhos" fica por extenso.

Objeto ou cenário novo: `@obj(...)` ou `@cen(...)` em `_motor/catalogo.py` (ou `extras.py` na pasta do episódio, se for só dele).

## Cenário que reage

Quando o personagem corre, anda ou cai, `roda.py` desloca as camadas: céu quase parado, árvores a 60%, chão a 100%, com poeira. Em lugar fechado ele corre numa esteira. `s.preso = True` desliga. Não deixe ninguém correndo na frente de fundo parado.

## Artefato por onda

`tools/ondas/ondaN.py` lista os episódios, hashtags e fontes; `python3 tools/ondas/onda.py N temas.json SAIDA/` monta a página, a lista, as capas e copia os vídeos.
