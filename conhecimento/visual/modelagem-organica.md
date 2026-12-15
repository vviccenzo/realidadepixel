# Modelagem orgânica por código

Pedido do usuário: manter o filtro pixel, mas parar de mostrar "só formas geométricas". O código está em `episodes/bruxo/organic.js` e `episodes/bruxo/models.js`.

## Ferramentas (`organic.js`)

| Função | Para quê |
| --- | --- |
| `vnoise`, `fbm` | Ruído 3D suave (valor), em oitavas |
| `warp(geo, amp, freq)` | Desloca cada vértice por um campo de ruído da sua posição. Vértices na mesma posição andam juntos, então caixas e cilindros não abrem nas costuras. Bom para pedras, tijolos, tábuas e degraus |
| `bump(geo, amp, freq)` | Empurra para fora ou para dentro a partir do centro: bolhas, copas, musgo, rochas |
| `sculpt(geo, f)` | Deforma uma esfera com uma função própria (corcunda, ombros largos, barriga, sobrancelha, maxilar) |
| `smoothIco(r, d)` | Icosaedro com vértices unidos, para sombreamento suave em vez de facetado |
| `trunk`, `branch` | Tronco torto com base alargada e raízes; galhos |
| `pineTier` | Camada de pinheiro em forma de estrela com pontas caídas |
| `canopy` | Copa de árvore feita de várias bolhas |
| `rock`, `grassClump`, `mushroom`, `vine` | Pedra, tufo de grama com lâminas curvas, cogumelo, cipó pendurado |

## Receitas

- **Monstro de musgo:** corpo esculpido (corcunda, ombros largos, barriga) e com textura de casca. Um manto de musgo cobre só a parte de cima: os vértices abaixo de uma linha ondulada encolhem para dentro do corpo. Braços em tubo com volumes, dedos de raiz com garras de osso, galhos nas costas, cogumelos, olhos vermelhos afundados e dentes.
- **Coração anatômico:** esfera esculpida com a ponta torta e estrias, átrios, aorta em arco com três ramos, veias azuis, coronárias na superfície e gordura amarela no topo.
- **Floresta:** 62% pinheiros (7 camadas) e o restante árvores de copa, com pedras e musgo, tronco caído, 150 tufos de grama e cogumelos (alguns brilham). Defina **zonas livres** (clareira, caminho da câmera, linha por onde o personagem anda).
- **Laboratório:** parede de pedras irregulares em dois tons, piso de lajotas, frascos com perfil curvo (`lathe`), livros, ervas penduradas e mesa com veio de madeira.
- **Torcida:** cápsula para o corpo e esfera para a cabeça e o cabelo, com cor da camisa sorteada entre 4 materiais e alguns braços levantados.

## Detalhes técnicos

- `mergeGeometries` exige o mesmo conjunto de atributos: normalize tudo (`toNonIndexed`, remover `uv`, ter `normal`) antes de juntar. Junte por material para manter o desempenho.
- Listras procedurais no material (`ramp(cor, { stripe: { axis, freq, amt } })`) dão casca de árvore, veio de madeira e fibras do músculo.
