# Painel de publicação

Uma página que roda só no seu computador. Confere cada vídeo, faz uma cópia sem metadados, monta o texto de cada rede e guarda o que já saiu. Quem faz login e publica é você.

## Usar

1. Dois cliques em `Abrir painel.bat`. Precisa do Node.js (`winget install OpenJS.NodeJS.LTS`) e do ffmpeg (`winget install Gyan.FFmpeg`).
2. Baixe o ZIP de uma onda e clique em **Importar ZIPs de Downloads**. Ou crie `fila/<episodio>/` com o MP4 e a capa.
3. Em cada rede: **Copiar texto**, **Mostrar arquivo**, **Abrir página**. Publique ou agende no site e marque no painel.

## Onde fica cada coisa

- `fila/`: originais; o painel nunca altera. `pronto/`: cópias limpas, as que você envia. `estado.json`: textos, datas e links (com cópia em `estado.json.bak`). Nada disso vai para o git.
- `redes.json`: endereço, limites, hashtags e lembretes de cada rede. Mudou algo num site? Ajuste aqui.
- `painel.cjs` e `painel.html`: o programa. `pagina/`: gera a página Agenda do Claude.

## Limites de propósito

Só atende `127.0.0.1`; não pede, lê ou guarda senha, cookie ou token; não clica em Publicar.
