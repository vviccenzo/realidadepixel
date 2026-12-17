# Realismo: filtro pixel, sem filtro e Blender

## O que dá o "cara de desenho"

1. O **filtro pixel**: 48 cores com pontilhado, contorno escuro e render em 360x640 ampliado 3x. É de propósito (identidade do @realidadepixel). **Decisão do usuário: manter o filtro.**
2. Os **modelos feitos por código**: mesmo sem filtro, o resultado fica no máximo "jogo indie estilizado". Humano realista exige modelo esculpido ou escaneado.

## Teste sem filtro

`tools/teste-sem-filtro/` renderiza as mesmas cenas com material PBR (`MeshStandardMaterial`), sombras projetadas, neblina e mapeamento ACES em 1080x1920. Resultado: luz e clima de cena noturna de jogo, mas com as mesmas formas. A pele ficou escura demais porque a conversão pegou a cor do meio da rampa.

```bash
cd tools/teste-sem-filtro && npx esbuild test.js --bundle --format=iife --outfile=bundle.js && node shot.mjs 3.6 18.2
```

## Blender (caminho para o realista)

- **PC do usuário:** RTX 4060. Na nuvem não há GPU (2 núcleos), então o Cycles levaria minutos por quadro.
- **Medido em 15/12/2026 (abertura do bruxo, Eevee, 1080x1920, 64 amostras):** cerca de 2 s por quadro (o primeiro levou 8 s), mais 0,7 s do mapa de contorno e 3 s para montar a cena. Cycles com OptiX não foi medido (estimativa: 10 a 30 s por quadro).
- **Integração:** MCP for Blender, antigo BlenderMCP ([github.com/ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender), consultado em 15/12/2026). Um complemento abre um servidor dentro do Blender (porta local 9876, sem senha) e executa código Python enviado pelo Claude; pode puxar texturas e HDRIs do Poly Haven.
  1. Requisitos: Blender e uv instalados.
  2. No terminal (PowerShell), com a versão fixada:
     ```powershell
     $env:PYTHONUTF8 = "1"   # sem isso o instalador quebra ao imprimir "→"
     $src = "git+https://github.com/ahujasid/mcp-for-blender@c1f669ad7766e6b7625f4a9d42d9b923e0c5ed3f"   # 2.6.6
     uvx --from $src mcp-for-blender install-addon
     claude mcp add blender -e PYTHONUTF8=1 -- uvx --from $src mcp-for-blender
     ```
  3. No Blender: Edit → Preferences → Add-ons → ativar "Interface: MCP for Blender".
  4. A cada uso: tecla N na janela 3D → aba "MCP for Blender" → "Start MCP Server".
- **Personagens realistas:** modelos prontos (Mixamo traz personagens com animações).
- **Divisão possível:** o Blender faz os planos cinematográficos e o motor da série desenha textos e rótulos por cima.

Status em 15/12/2026: Blender 5.3.1 (Steam) com o complemento 2.6.6 instalado e MCP registrado no Claude Code só para este projeto. Um quadro de teste pronto (abaixo); nenhuma animação ainda. A decisão de manter o filtro pixel continua valendo.

## Quadro de teste: abertura do bruxo (3,6 s)

Arquivos em `episodes/bruxo/blender/`: `ponte.mjs` e `pagina.js` (motor <-> Blender), `cena.py` (monta a cena), `abertura.blend` e `comparacao.png` (atual | Blender com filtro | Blender sem filtro).

1. `node episodes/bruxo/blender/ponte.mjs exportar 3.6 <pasta>` gera `cena.glb` com a mesma pose, câmera e modelos do motor.
2. No Blender: executar `cena.py`, depois `s = montar("<pasta>/cena.glb")`, renderizar `s` e chamar `profundidade(s, "<pasta>/prof.png")`.
3. `node episodes/bruxo/blender/ponte.mjs filtrar 3.6 <pasta> <render.png> <pasta>/prof.png` aplica as 48 cores, o contorno, os efeitos e os textos.

O que funcionou:
- **Fios de verdade** (musgo, cabelo, grama) e **casca com relevo** mudam mais a imagem do que a luz sozinha, e sobrevivem ao filtro.
- **Neblina roxa e fina.** Azul-acinzentada ou densa, ela cai na rampa `metal` e a cena inteira vira cinza.
- **Emissão baixa nos olhos** (cerca de 2): acima disso estoura em branco e perde o vermelho.
- **Contorno pela profundidade do Blender**, sem grama, fios e chão. O contorno do motor não serve, porque a casca muda a silhueta.

## Personagem realista (MPFB, 15/12/2026)

O usuário quer o personagem **realista**: não reaproveitar a malha de `common/character.js` em cenas no Blender. Script: `episodes/bruxo/blender/pessoa.py` (`s = montar_rosto()`; rode `cena.py` antes para ter a floresta no fundo). Comparação em `personagem.png`: sem filtro | filtro leve | filtro atual.

- **MPFB 2.0.18** ([extensions.blender.org](https://extensions.blender.org/add-ons/mpfb/), GPL-3.0) funciona no Blender 5.3.1. Instalar pelo zip oficial.
- **Pacote "MakeHuman system assets"** (267 MB, tudo CC0): [página oficial](https://static.makehumancommunity.org/assets/assetpacks/makehuman_system_assets.html). Carregar com `bpy.ops.mpfb.load_pack`. O `.blend` aponta para as texturas na pasta do MPFB.
- **Pele:** a textura `old_caucasian_male` tem rugas e poros de foto. Usar a própria textura como relevo, fraco (0,0016 m); com 0,0035 a pele vira couro.
- **Cabelo, barba e sobrancelha:** curvas de cabelo com 0,05 mm de raio, semeadas na malha e penteadas por código. É o que mais tira a cara de boneco.
- **Render:** 13,5 s por quadro (Eevee, 1080x1920, 96 amostras), bem mais que a cena da floresta (2 s).
- **Filtro:** as 48 cores em 360x640 apagam rugas e deixam os olhos âmbar avermelhados. O filtro leve (540x960, 128 cores tiradas da própria imagem) preserva o rosto. Decisão do usuário pendente.
- **Marca:** cabelo branco + cicatriz no olho + olhos de gato lembram personagem existente. Este tem cabelo castanho, barba cheia e cicatriz na bochecha.

## Vídeo inteiro no Blender (16/12/2026, em andamento)

Decisão do usuário: personagem humano do MPFB, mas **cartunesco** ("realista demais beira o vale da estranheza"), com filtro leve (540x960, 128 cores por cena) e movimento solto.

1. `node episodes/bruxo/blender/ponte.mjs video 0 <pasta>` exporta modelos, poses e a camada de textos.
2. `LEVE=1 blender -b --python episodes/bruxo/blender/video.py -- <pasta> <cena>` renderiza uma cena. Continua de onde parou.
3. `node episodes/bruxo/blender/compor.mjs <pasta> <saida.mp4> [cena]` junta imagem, textos e áudio.

- **Estilo** (`corpo.py`): cabeça 1,27x, mãos 1,16x, pés 1,12x, região dos olhos inchada em 42%, pele sem poros e cabelo em mechas grossas.
- **Movimento** (`vida()` em `corpo.py`): copiar as poses do motor osso a osso fica seco. Molas em coluna, cabeça e braços dão o atraso; o quadril gira com o passo e o peito contra ele; a saia do casaco tem mola própria. O pé fica plantado por cinemática inversa.
- **Placa (RTX 4060, 8 GB):** um render por vez. Dois em paralelo usaram 7,1 GB e 100%. No modo leve: 2,6 s por quadro, 5,8 GB, 65 °C.
