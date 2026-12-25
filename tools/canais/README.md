# Central e acervo do canal de jogos

- `canais.json`: nome de cada canal. O do canal de jogos está vazio até o usuário decidir; preencher aqui e montar de novo.
- `acervo_jogos.py SAIDA/`: monta o acervo de jogos a partir da página de `tools/acervo/`, de `jogos/*/` e de `jogos/temas.json`. SAIDA já precisa ter `v/*.mp4` e `c/*.png` (270x480).
- `central.py ACERVO/ SAIDA/`: monta a página que junta os dois canais (capas, busca e links para os acervos). `links.json` guarda os endereços.
- Acervo de jogos: https://claude.ai/artifact/RzJ7JfRstkxeZENrS8PasM (as decisões de tema ficam no banco dele, coleção `decisoes`, igual ao outro acervo).
- `tools/acervo/index.html` e `temas.js` são cópia do que está no ar em 25/12/2026: outra sessão também edita o acervo, então reler a versão no ar antes de enviar.
