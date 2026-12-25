# Publicação

Programa os vídeos no YouTube e no TikTok pelo Chrome do usuário, quando o computador liga.

- `agenda.py`: monta a agenda (2 por dia, 12:00 e 18:00 de Brasília, 5/1 a 5/4/2027) e a página "Agenda de publicação".
- `kit/`: o que vai para o computador. `COMO-PUBLICAR.md` são as instruções para o Claude; `publicar.js` escolhe o que postar e guarda o que já foi; os `.bat` ligam tudo ao início do Windows.
- `kit/contas.txt` e `kit/agenda-slug.txt` ficam só na página, fora do git.

Por que pelo navegador: envio pela API do YouTube sem auditoria do Google pode ficar preso como privado ([referência](https://developers.google.com/youtube/v3/docs/videos/insert)). O envio de arquivo pelo Claude no Chrome aceita até 10 MB por vez ([doc](https://code.claude.com/docs/en/chrome)); o maior vídeo da agenda tem 8,9 MB.

Canal de jogos: entra na agenda quando tiver nome e vídeos finais; o campo `canal` já existe.
