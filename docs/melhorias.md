# Pontos de melhoria do código

Lista para análise, da mais impactante para a menos.

## Motor (`common/`)

1. **Levar o sistema de animação do bruxo para `common/`.** `anim.js` (quadros-chave, atraso em cadeia, molas, parado vivo, ciclos, limites) e as pálpebras só existem em `episodes/bruxo`. Os outros episódios ainda usam poses fixas.
2. **Levar a modelagem orgânica para `common/`.** `episodes/bruxo/organic.js` serve para qualquer cenário.
3. **Foot planting (IK de duas articulações)** para os pés não deslizarem na caminhada e na corrida.
4. **Câmera com mola e tremor por evento**, em vez de interpolar cada plano à mão em `shot()`. (O bruxo já tem balanço de câmera na mão e tranco no tropeço.)
4b. **Levar a iluminação 3D (`lighting(t)`) para os outros episódios 3D** (dragão, raio, zênite). Hoje só o bruxo usa.
5. **Fonte:** faltam `$`, `♪`, `≈` e `✓` em `font.js`.
6. **Desempenho:** `springPose` recalcula 1,4 s de simulação a cada quadro (cerca de 126 passos). Como o render é sequencial, dá para guardar o estado do quadro anterior e só cair na simulação completa nos quadros soltos (`--frames`).
7. **Render paralelo:** dividir o vídeo em trechos renderizados em processos separados e juntar com o concat do ffmpeg.
8. **Testes de enquadramento automáticos:** projetar a caixa do personagem e avisar quando ele sai do quadro ou fica atrás de títulos.

## Episódios

- `episodes/pulo/script.js`: o C# nunca foi testado num projeto Unity real.
- `episodes/mente` e `episodes/pulo` repetem utilitários 2D (`R`, `disc`, `line`, balões, rótulos) que poderiam ir para `common/`.
- Os episódios mais antigos (`raio`, `zenite`, `relogio`) usam o `common/` de antes das mudanças de dezembro; vale renderizar de novo para conferir se nada quebrou.
- Muitos números e textos ficam escritos direto no código. Uma tabela de fatos por episódio, ligada à `conhecimento/`, evitaria divergência entre o vídeo e a fonte.
