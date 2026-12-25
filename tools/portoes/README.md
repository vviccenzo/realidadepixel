# Portões de verificação

Nenhum vídeo do quadro de jogos avança sem passar. O motor chama os portões sozinho: `voz.py` não gera voz e `render.cjs video` não renderiza com portão fechado; `som.py` mede o arquivo no fim.

| Portão | O que barra |
|---|---|
| `fatos` | Frase sem classificação; fato sem **duas pesquisas**; site repetido entre a 1ª e a 2ª; mesma busca repetida; pesquisa com mais de 45 dias; número ou palavra absoluta ("sempre", "ninguém") sem fonte; fonte contrária sem explicação; um site com mais de 25% da 2ª passada do lote |
| `roteiro` | Abertura longa, frase comprida, final solto, frase ou abertura igual à de outro roteiro, valor diferente do combinado (bomba 40 s), leitura crítica sem resposta, texto alterado depois da leitura |
| `voz` | Voz de outro texto, fora de 62 a 76 s, pausa longa, ritmo ruim |
| `cena` | Cena que quebra ou espera palavra que ninguém fala |
| `final` | Formato, volume, pico, silêncio seco, imagem parada mais de 2,5 s, tela preta, clarões demais, vídeo mais velho que o texto |
| `olhar` | Vídeo que ninguém viu depois do último render, ou com defeito anotado em aberto |

Só depois dos seis existe `pronto.mp4`, o único arquivo que se envia.

## Uso
```
python3 tools/portoes/portao.py jogos/02-recarga            # todos
python3 tools/portoes/portao.py jogos/02-recarga fatos      # um só
python3 tools/portoes/portao.py jogos/02-recarga carimbo    # depois de reler o texto inteiro
python3 tools/portoes/teste.py                              # tenta burlar cada portão
```

## `verificacao.json`
- `fatos`: `afirmacao`, `trechos` (pedaços exatos da fala), `v1` e `v2` (`data`, `busca`, `fontes` com `url` e `diz`), `veredito` (`confirmado` ou `ajustado`), e se houver `contra` + `por_que_vale`, `obs`.
- `calculos`: conta ou simulação nossa, com `prova`. `livres`: `cena`, `conselho`, `opiniao` ou `chamada`.
- `leitura`: respostas às perguntas de `regras.json`.

## Como pesquisar
1. Primeira passada: busca aberta. Segunda: **outra busca, com os sites da primeira bloqueados**.
2. Se o resultado não deixa claro qual site disse o quê, repetir a busca só naquele site. Não citar no chute.
3. Não confirmou nas duas? Muda o texto para o que as fontes sustentam ou corta.

## Limites
- O programa confere se a pesquisa foi feita e registrada, não se a fonte está certa. Guias de fãs copiam uns aos outros: dois sites não são sempre duas provas.
- As fontes do lote 1 foram lidas pelos resumos da busca, sem abrir as páginas.
- `conselho` e `opiniao` são declarados por quem escreve: não usar para esconder um fato.
- Ligado só ao motor de `jogos/`. A série de ficção (`motor2d/`, `episodes-2d/`) usa outro formato de roteiro e ainda não passa por aqui.
