# Gamedev ep. 1: física do pulo na Unity

Produzido em dezembro de 2026 (2:42). Roteiro: [docs/roteiros/fisica.html](../../docs/roteiros/fisica.html). Código: `episodes/pulo` (`physics.js` simula a física de verdade; `script.js` traz o C# mostrado).

## Física

- Integração de Euler semi-implícita: primeiro a velocidade, depois a posição. No vídeo o passo é 0,02 s (o `FixedUpdate` padrão da Unity).
- Velocidade de pulo para atingir a altura h: v₀ = √(2·g·h).
- "Pulo melhor": gravidade multiplicada na queda (`fallMultiplier` 2,5) e quando o botão é solto cedo (`lowJumpMultiplier` 2). O pulo fica rápido e controlável.

## Unity 6

- `Rigidbody2D.velocity` foi renomeado para **`Rigidbody2D.linearVelocity`** na Unity 6000.0.11. O código do vídeo usa o nome novo.
- A gravidade 2D padrão é `Physics2D.gravity = (0, -9.8)`.
- Entrada pelo Input System: `Keyboard.current.spaceKey.wasPressedThisFrame` / `isPressed`.

> O script C# não foi testado num projeto Unity real. Teste antes de publicar como tutorial definitivo.
