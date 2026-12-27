# DeLorean máquina do tempo (3D)

Modelo feito do zero em código (Python + Blender), usando só as 5 imagens públicas de
["A Certain DeLorean"](https://blendswap.com/blend/9273), de ChrisKuhn (CC-BY 4.0), como referência visual.
Nenhum arquivo dele foi baixado. Ao publicar, vale creditar: *referência: "A Certain DeLorean", ChrisKuhn, CC-BY 4.0*.

| Arquivo | O que é |
|---|---|
| `delorean.blend` | cena pronta (Blender 5.3), com luzes, chão e controles |
| `delorean.glb` | o carro para outros programas (portas fechadas, rodas no chão; os controles não vão junto) |
| `montar.py` | gera os dois: `python montar.py glb` |
| `render.py` | `python render.py <pasta> tras,frente,baixo,painel,fluxo,lado,chao,costas 1200 48` |
| `filme/` | curta "88": cenário, animação, som e edição no EffectCraft; `RENDERIZAR.bat` faz a versão final numa placa NVIDIA (roteiro em `docs/roteiros/delorean-88.md`) |
| `carroceria.py`, `exterior.py`, `interior.py`, `embaixo.py`, `base.py` | as peças e as ferramentas de modelagem |

**Controles:** selecione o vazio `DeLorean` → Object Properties → Custom Properties: `portas` (0 a 1) e `hover` (0 a 1). Dá para animar os dois.
Para girar as rodas, gire em Y os vazios `Giro_*`; o volante é o objeto `Volante`.

Escala real em metros, frente em +X. Os scripts rodam sem abrir o Blender, com `pip install bpy`.
