# Episódio B — "A Onda Zênite funcionaria?" (prompt mestre v3)

```
EPISODE
TOPIC: Um núcleo girando no peito conseguiria disparar a Onda Zênite?
FICTION: Uma lutadora (personagem original) gira um núcleo no peito a 9.600 RPM e dispara pela palma uma onda de 3 s que corta aço.
HOOK NUMBER: o núcleo só dá 39% do golpe
SOURCE: volante de inércia (flywheel) de aço no peito: energia cinética de rotação
CHAIN: 1) volante (mecânica) > 2) eixo e rolamentos > 3) gerador de ímãs (elétrica) > 4) cabos pelo braço > 5) laser na palma (luz)
LOSSES: gerador ~10%, laser ~60%; efeito colateral: giroscópio no peito
REQUIRED vs AVAILABLE: 3 s × 1.000 W = 3.000 J de luz pedem 8.333 J no volante; ele guarda 3.234 J
HERO OBJECTS: lutadora, núcleo-volante (disco, rolamentos, gerador), emissor laser da palma
COUNTER: rotação do volante, em RPM (9.600 em tempo real)
VERDICT: Quase: o núcleo dá 1,2 s dos 3 s de onda (39%)
TWIST: a 15.400 RPM daria certo, mas girar o corpo exigiria 31 N·m contra o giroscópio
DURATION: 45 seconds, 1080x1920, 30 fps
ON-SCREEN LANGUAGE: Brazilian Portuguese, with full accents
WATERMARK: @vixenzo
```

## Números
| Grandeza | Valor |
|---|---|
| Volante | disco de aço, 2 kg, raio 8 cm → I = ½·m·r² = 0,0064 kg·m² |
| 9.600 RPM | ω = 1.005 rad/s; borda a 80 m/s (aço comercial vai até ~200–250 m/s) |
| Energia guardada | E = ½·I·ω² = 3.234 J |
| Gerador 90% | 2.911 J elétricos (323 J viram calor) |
| Laser 40% (25–50%) | 1.164 J de luz (1.746 J viram calor) → 1,16 s de onda de 1.000 W |
| Onda da ficção | 3 s × 1.000 W = 3.000 J de luz → precisa 3.000 ÷ 0,40 ÷ 0,90 = 8.333 J no volante |
| Lacuna | 8.333 ÷ 3.234 = 2,6× (39% do necessário) |
| Comparação | 8.333 J = erguer 85 kg a 10 m |
| Giroscópio | L = I·ω = 6,4 kg·m²/s; virar o tronco a 3 rad/s exige 19 N·m (≈ segurar 2 kg com o braço esticado) |
| Virada | 8.333 J pede ω = 1.614 rad/s = 15.400 RPM (borda a 129 m/s, ainda abaixo do limite) → 31 N·m ao virar |

Contador = 9.600 RPM ÷ fator (4× = 2.400, 32× = 300, 64× = 150).

## Trilha de velocidade
1× até 10 s · 1→4× (10–11 s) · 4→32× (12,5–13 s) · 32→64× (15–15,5 s) · 64→1× (24–24,5 s)

## Capítulos
| # | Tempo | Pergunta | Afirmação | Câmera / revelação | Fluxo | Velocidade |
|---|---|---|---|---|---|---|
| 1 FICÇÃO | 0–8 | COMO É NA FICÇÃO? | gancho: "A ONDA ZÊNITE FUNCIONA? O NÚCLEO DÁ SÓ 39%"; onda de 3 s = 3.000 J de luz | órbita, antecipação, disparo | luz | real |
| 2 FONTE | 8–15 | DE ONDE VIRIA? | 2 kg a 9.600 RPM = 3.234 J | casca do peito, volante revelado, aproximação | mecânica em laço no volante | 4×, 32× |
| 3 CADEIA | 15–24 | COMO VIRA LUZ? | gerador 3.234 → 2.911 J; laser → 1.164 J | rolamentos e bobinas, depois braço até a palma | mecânica + elétrica, depois elétrica + luz; calor ramifica | 64× |
| 4 CUSTO | 24–31 | QUANTO SE PERDE? | 2.070 J de calor; virar o tronco = 19 N·m | lutadora gira o tronco, seta de torque | calor + mecânica | real |
| 5 LACUNA | 31–38 | QUANTO FALTA? | precisa 8.333 J, tem 3.234 J (2,6×) = erguer 85 kg a 10 m | painel de barras lineares | orçamento | real |
| 6 VEREDITO | 38–45 | FUNCIONA? | carimbo QUASE · 1,2 s de 3 s; virada 15.400 RPM | plano geral | — | real |

## Revisão (90 s)
- Duração 90 s (STRETCH = 2), eventos a cada 2 batidas de 120 BPM.
- Torque do giroscópio agora mostra a premissa: virar o tronco a 3 rad/s = 19 N·m (31 N·m a 15.400 RPM).
