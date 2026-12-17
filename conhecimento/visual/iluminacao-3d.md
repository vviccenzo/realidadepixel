# Iluminação 3D (sombras, luz por cena, luzes pontuais, neblina)

Feito em 15/12/2026 para o bruxo. Antes, a luz era fixa em relação à câmera, não havia sombra projetada (só uma mancha sob os pés) e as cenas noturnas pareciam dia. Player com comparação antes/depois: [Bruxo: 3D novo](https://claude.ai/artifact/UYMyqP7ucaV459i6PPjgT2).

## Como ligar num episódio

O sistema é opcional: os episódios antigos continuam iguais. Basta a classe `Mechanism` do episódio ter um método `lighting(t)` que devolve a configuração da cena (ou `null` para o visual antigo):

```js
lighting(t) {
  return {
    dir: [-0.6, 0.6, 0.5],          // direção DE ONDE vem a luz principal (mundo)
    amb: -0.14,                      // escurece/clareia a cena toda (noite ≈ -0.15, dia ≈ 0)
    shadow: { center: [x, y, z], half: 8, size: 2048, bias: 0.002, k: 1 },  // caixa da sombra em volta do foco
    points: [{ pos: [x, y, z], i: 0.9, r: 3.2, c: rgb01(RAMPS.red[2]) }],    // até 3 luzes pontuais
    fog: { c: rgb01(RAMPS.ink[2]), near: 7, far: 34, max: 0.75 },            // neblina até a cor do fundo
  };
}
```

## Onde está no código

- `common/materials.js`: `LIGHT` são uniforms compartilhados por todos os materiais `ramp()`; o shader calcula luz no espaço do mundo, sombra, luzes pontuais e neblina, sempre caindo nas cores da paleta (pontilhado Bayer para misturar).
- `common/scenebase.js`: `lightPass(t)` renderiza o mapa de sombra (câmera ortográfica na direção da luz, `MeshDepthMaterial` com empacotamento RGBA) antes do passe de cor. Objetos que emitem luz, transparentes, fantasmas e com `userData.noShadow` não projetam sombra.
- `episodes/bruxo/scene.js`: `lighting(t)` por cena e a câmera na mão em `setCamera`.

## Receitas que funcionaram

- **Noite:** luz da lua vinda da frente-esquerda, `amb` -0.14, neblina `ink[2]` de 7 a 34 m.
- **Luz de recorte no herói** ("heroKey"): luz pontual cor de osso 2,3 m acima e um pouco à frente dele, raio 1,7 m. Sem ela o cabelo branco fica marrom-acinzentado na noite.
- **Laboratório:** `amb` -0.24 para as luzes aparecerem; caldeirão verde-água (raio 4,6 m) e velas douradas (2,8 m).
- **Pista:** sol mais baixo (`dir` y 0,55) para a sombra ficar comprida e visível.
- **Cenas microscópicas (vírus, olho):** só luz de mundo, sem sombra (com sombra surgiam blocos estranhos dentro da célula).

## Cuidados

- Com a luz principal muito forte, a luz pontual some (a rampa já está no topo). Baixe o `amb` para as luzes aparecerem.
- As cenas com o efeito de escuridão do `fx.js` (olhos no escuro) já são escuras: não escureça de novo.
- Em material duplicado com `.clone()` os uniforms deixam de ser compartilhados. Crie materiais novos com `ramp()`.
