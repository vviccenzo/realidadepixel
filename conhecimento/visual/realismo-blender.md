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
- **Estimativas (não medidas):** Eevee em 1080x1920, 1 a 3 s por quadro (1 a 2 h por episódio de 72 s); Cycles com OptiX, 10 a 30 s por quadro.
- **Integração:** BlenderMCP ([github.com/ahujasid/blender-mcp](https://github.com/ahujasid/blender-mcp)). Um complemento abre um servidor dentro do Blender e executa código Python enviado pelo Claude; pode puxar texturas e HDRIs do Poly Haven.
  1. Instalar o Blender (blender.org).
  2. Instalar o uv: `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`.
  3. No Claude Desktop (Settings → Developer → Edit Config): `{ "mcpServers": { "blender": { "command": "uvx", "args": ["blender-mcp"] } } }`.
  4. No Blender: Edit → Preferences → Add-ons → Install, escolher `addon.py` e ativar "Interface: Blender MCP".
  5. Aba BlenderMCP (tecla N) → marcar Poly Haven → "Connect to Claude".
- **Personagens realistas:** modelos prontos (Mixamo traz personagens com animações).
- **Divisão possível:** o Blender faz os planos cinematográficos e o motor da série desenha textos e rótulos por cima.

Status em 15/12/2026: não instalado; o usuário optou por manter o pixel com modelos orgânicos.
