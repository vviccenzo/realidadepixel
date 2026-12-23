# Acervo em artefato

Página privada com os vídeos, títulos, hashtags, narração e fontes: https://claude.ai/artifact/K3d9aLFz4NCnfREMZ9tYiB

- `conv.sh`: gera a cópia leve (x264 crf 15) e a capa. `dados.py`: monta `videos.json` (as capas foram depois juntadas em `capas.json`, id -> data URI, e o campo `capa` saiu do `videos.json`).
- Limites: 32 MB por arquivo, 64 MB por envio, 256 MB por artefato (241 MB em 23/12/2026).
- Ao reduzir o áudio para 128 kbps, usar `alimiter=limit=0.708:level=0`: sem ele o pico sobe para perto de 0 dB.
- **Aba Temas:** `temas_novos.py` (temas pesquisados em 23/12/2026) + `docs/roteiros/estoque-temas.md` -> `temas.py PASTA` -> `temas.json`; a aba é `temas.js`, separada do script da página.
- Outras sessões também editam o artefato (programação do YouTube): ler a versão atual antes de enviar e mandar só os arquivos mudados.
