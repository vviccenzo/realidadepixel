# Episódio A — "Um raio saindo da mão?" (prompt mestre v3)

```
EPISODE
TOPIC: Dá para disparar um raio de energia pela mão usando só a energia do próprio corpo?
FICTION: Um herói (personagem original) abre a palma e dispara um feixe que corta uma chapa de aço.
HOOK NUMBER: precisaria de 28 de você
SOURCE: energia química da gordura e da comida, liberada pelas mitocôndrias dos músculos
CHAIN: 1) gordura/comida (química) > 2) sangue leva combustível > 3) mitocôndria faz ATP > 4) músculo contrai (mecânica) > 5) gerador de aperto (elétrica) > 6) laser (luz)
LOSSES: músculo ~75% vira calor; gerador ~10%; laser ~60% (eficiência de 30–50%)
REQUIRED vs AVAILABLE: 2.778 W mecânicos para 1.000 W de luz, contra ~100 W sustentáveis
HERO OBJECTS: personagem, braço (ossos, bíceps em fibras, tendões, vasos), mitocôndria, luva gerador-laser
COUNTER: potência química gasta para manter o raio, em W (11.111 W em tempo real)
VERDICT: Não: o corpo entrega ~100 W, o raio pede 2.778 W, 28× mais
TWIST: comida não é o limite: 1 banana daria 40 s de raio; o limite é a potência
DURATION: 45 seconds, 1080x1920, 30 fps
ON-SCREEN LANGUAGE: Brazilian Portuguese, with full accents
WATERMARK: @vixenzo
```

## Números (todos derivados da mesma cadeia)
| Grandeza | Valor | Origem |
|---|---|---|
| Luz do raio | 1.000 W | classe de laser de corte (~1 kW corta aço) |
| Laser, eletricidade → luz | 40% (faixa real 25–50%) | lasers de fibra industriais |
| Eletricidade necessária | 1.000 ÷ 0,40 = 2.500 W | — |
| Gerador, mecânica → eletricidade | 90% | ímã permanente, >90% |
| Trabalho mecânico necessário | 2.500 ÷ 0,90 = 2.778 W | — |
| Músculo, química → movimento | 25% (faixa 18–26%) | eficiência muscular |
| Potência química gasta | 2.778 ÷ 0,25 = 11.111 W | contador do HUD |
| Calor nos músculos | 75% = 8.333 W | — |
| 1 min de raio aquece o corpo | 500 kJ ÷ (70 kg × 2,98–3,47 kJ/kg·°C) = +2,1 a +2,4 °C | calor específico do corpo |
| Calor no laser | 1.500 W, na mão | — |
| Disponível | ~100 W sustentados | pessoa saudável |
| Lacuna | 2.778 ÷ 100 = 28× | = 28 pessoas pedalando |
| Gordura corporal | 14 kg × 32 MJ/kg ≈ 450 MJ | 1 kg de gordura corporal ≈ 32 MJ |
| 1 banana | 105 kcal = 439 kJ × 0,25 × 0,90 × 0,40 = 39,5 kJ de luz ≈ 40 s de raio | — |

Contador = 11.111 W ÷ fator de lentidão (4× = 2.778, 32× = 347, 64× = 174).

## Trilha de velocidade
1× até 15 s · 1→4× (15–16 s) · 4→32× (17,5–18 s) · 32→64× (19–19,5 s) · 64→1× (24–24,5 s, subida)

## Capítulos (120 BPM, cortes em batidas)
| # | Tempo | Pergunta (banner) | Afirmação com número | Câmera / revelação | Fluxo | Velocidade | Sons |
|---|---|---|---|---|---|---|---|
| 1 FICÇÃO | 0–8 | COMO É NA FICÇÃO? | gancho 0–2 s: "UM RAIO SAINDO DA MÃO? PRECISARIA DE 28 DE VOCÊ"; raio de 1.000 W corta a chapa | órbita no herói; antecipação, braço sobe, disparo 4 s | luz (palma → chapa) | real | baixo; zap; thunk no título |
| 2 FONTE | 8–15 | DE ONDE VIRIA? | 14 kg de gordura ≈ 450 MJ | corte para dentro: pele vira casca, gordura e vasos aparecem | química: gordura → veia cava → coração → aorta → braço | real | + arpejo; borbulhas (química) |
| 3 CADEIA | 15–24 | COMO VIRA LUZ? | músculo: 11.111 W → 2.778 W; gerador → 2.500 W; laser → 1.000 W | aproxima no braço (ossos, fibras) → mitocôndria ampliada → corte para a luva | química + mecânica juntas, depois elétrica + luz; perdas em calor ramificando | 4×, 32×, 64× | só baixo + bateria; clank, faísca |
| 4 CUSTO | 24–31 | QUANTO SE PERDE? | 8.333 W de calor; 1 min de raio = +2 °C no corpo; 1.500 W de calor na mão | órbita, nuvens de calor saindo do corpo e da luva | calor + luz juntos | volta ao real (24 s) | + arpejo + melodia A; chiado (calor) |
| 5 LACUNA | 31–38 | QUANTO FALTA? | precisa 2.778 W, tem 100 W: 28× (escala log) | personagem recua, painel de barras | orçamento drenando | real | + bateria, melodia B |
| 6 VEREDITO | 38–45 | FUNCIONA? | carimbo NÃO · 28×; virada: 1 banana = 40 s de raio | plano geral | — | real | mix completo, impacto do carimbo |

## Revisão (90 s)
- Duração 90 s: a história de 45 s roda a meio ritmo (STRETCH = 2); cada evento cai a cada 2 batidas de 120 BPM. Movimento em "VELOCIDADE REAL" continua em tempo real.
- Correção anatômica: a gordura chega ao coração pela **veia cava** e sai pela **aorta** (antes o fluxo subia pela aorta, sentido errado).
- Quem aperta a manopla são os músculos do **antebraço** (antes rotulado como bíceps).
- Removido "ESTÔMAGO: COMIDA VIRA GLICOSE" (quem absorve é o intestino; fora do foco).
- Aquecimento mostrado como faixa: +2 a 2,4 °C por minuto de raio.
