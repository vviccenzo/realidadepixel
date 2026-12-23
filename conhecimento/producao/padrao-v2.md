# Padrão de qualidade v2 (18/12/2026)

Origem: análise completa do vídeo `raiva-narrado.mp4` enviada pelo usuário, que disse "isso vale pra todos os vídeos".
Use isto como checklist em todo episódio novo e ao refazer os antigos.

## Já resolvido no motor (copie estes arquivos de `episodes-2d/raiva/`)
`padrao2.py`, `novo.py`, `epsm.py`, `ep.py`, `som2.py`, `musica2.py`.
- **Enquadramento:** `GROUND = 340` (antes 262). A legenda fica em `SUBY = 352`, fora dos 20% finais. O título começa em y 70 e termina até y 134. O @ fica em escala 2, centrado em y 50. Personagem padrão em `RS = 1,25` (antes 0,8).
- **Watt:** fica em `novo.WATT_XY = (238, 140)`, no canto de cima à direita da cena; deixe esse canto livre. Ganhou boca (sorriso, reta ou aberta, conforme o humor), para o mostrador não parecer boca triste.
- **Legenda:**
  - números em algarismos ("430 KG", "1.700", "2026");
  - até 4 itens por bloco;
  - nenhuma linha termina em artigo, preposição ou número solto;
  - palavras ainda não faladas aparecem em cinza claro;
  - `padrao2.DISPLAY` troca a grafia da voz pela da tela (escreva "Uót" no roteiro, que a legenda mostra WATT).
- **Sem contorno pontilhado** nos personagens.
- **Animação em passos:** 12 poses por segundo (`novo.main`). O render também fica mais rápido.
- **Câmera:** `N.punch(img, cx, cy, z=2, y0, y1)` dá zoom inteiro (o pixel continua quadrado). Use em 4 ou 5 momentos-chave, por 0,6 a 1,2 s, com tremida se for impacto.
- **Trilha:**
  - pulso: bumbo em todo tempo e chocalho nos contratempos;
  - progressão e energia mudam por capítulo;
  - acordes uma oitava acima e mais baixos;
  - baixo com harmônicos, para o celular tocar;
  - os silêncios dramáticos abaixam para 25% em vez de zerar;
  - fade de 0,6 s no fim.
- **Efeitos:** os pequenos (step, scan, holo, toss, squeak, cough, gulp, seal) tocam baixo. Marque o momento grande com um 4º item 'big' no evento: `(t, 'stamp', 0.2, 'big')`.
- **Mixagem:** `voz.py mix ... --musica-db -19` (a trilha precisa ficar 12 dB ou mais abaixo da voz).

## Roteiro (vale para todo episódio)
- O que o gancho mostra ou promete (ex.: levantar um carro) é fechado com conta no capítulo certo.
- Um número só para a mesma coisa do começo ao fim (nada de 400 num lugar e 430 em outro).
- Cada capítulo serve à tese: corte o fato curioso que não responde à pergunta do vídeo.
- Explique de onde vem cada número ("um gigante de 3 m pesa uns 500 kg").
- Use o número mais forte que a fonte sustenta.
- Placar com cerca de 5 s ("Nota do Uót: impossível." mais uma frase), sem repetir os capítulos.
- O conteúdo começa até uns 16 s.
- Apresente o Watt no gancho ("e o Uót, nosso medidor, dá a nota").
- Escreva "nossa cobaia" (cobaia é palavra feminina).
- "E no humano?" segue a regra da memória: só quando a frase seguinte fala do corpo ou da mente humana. Nunca como pergunta vazia.
- Final com pagamento:
  - a imagem faz o que a narração diz (se "ficou vermelho", fica vermelho de verdade);
  - termina com uma pergunta para os comentários;
  - o último quadro emenda com o primeiro (loop), nunca quadro preto nem clarão.
- Pausas: gere a voz com `--respiro 0.35`.
- Nome de franquia continua fora do vídeo, mesmo quando a análise sugere usar. Na legenda do post pode.

## Direção e animação (por episódio)
- Personagem grande, com a mesma escala no mesmo cenário em todas as cenas.
- Personagem com contraste em relação ao fundo: roupa escura não fica sobre fundo escuro.
- Nada de 30 s ou mais no mesmo cenário parado: troque o fundo, o ângulo ou use punch.
- O título de cima não repete a legenda. Ele mostra o número ou a ideia-chave, não a frase.
- Selo de capítulo na tela por pelo menos 1,5 s.
- Esquemas com rótulo (o que é cada forma). Objetos reconhecíveis (comida que parece comida, barra que parece barra).
- Contadores com sentido físico: o peso aparece inteiro antes de levantar, não sobe durante o levantamento.
- O estado da tela bate com o da narração (personagem com raiva e monitor calmo é erro).
- Itens contáveis precisam dar para contar (6 pessoas = 6 bonecos separados).
- Objetos acompanham a inclinação de onde estão (bonecos em cima da gangorra).
- O Watt reage aos momentos (humor 'wow', pulo), não fica só parado.
