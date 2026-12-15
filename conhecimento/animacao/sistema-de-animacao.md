# Sistema de animação (episódio "bruxo")

O código está em `episodes/bruxo/anim.js` (biblioteca) e `episodes/bruxo/hero.js` (atuação cena a cena). O estudo que o embasa está em [estudo-animacao-personagem.md](estudo-animacao-personagem.md).

## Camadas, de baixo para cima

1. **Clipe de quadros-chave** (`sampleClip(keys, u)`): uma lista `K(t, pose, curva)`. Cada canal lê o clipe com o atraso do seu grupo (`DELAY`: núcleo 0, tronco 0,03 s, ombro 0,05, cabeça 0,07, cotovelo 0,09, mão 0,13). Curvas disponíveis em `EASE`: `lin`, `io` (*slow in/out*), `out`, `in`, `back` (passa do ponto e volta) e `snap`.
2. **Ciclos procedurais:** `walkPose(fase)` pelo método do contato; `runPose(fase, k, drive)` com fase no ar (com `drive` = 1 na largada: corpo baixo e passos curtos).
3. **Parado vivo** (`alive(pose, t, k, opções)`): respiração com braços atrasados, troca de peso a cada ~4,5 s (quadril, inclinação da pelve, compensação da coluna, joelho livre relaxa), olhar com derivas lentas e viradas rápidas, e dedos que se mexem. `k` controla a intensidade; ações fortes usam 0 a 0,4.
4. **Olhar** (`lookAt(pose, direção local, peso)`): gira a cabeça (até 70°) e um pouco o tronco na direção de um alvo do mundo.
5. **Molas** (`springPose(alvo, u)`): cada canal persegue o alvo por uma mola com amortecimento (`SPRING`: ômega e zeta por grupo). A simulação recomeça 1,4 s antes do quadro pedido, para qualquer quadro poder ser renderizado sozinho.
6. **Limites** (`clampPose`): os limites anatômicos no sistema de eixos do rig.
7. **Piscadas** (`blinkAt(t, forçadas)`): naturais a cada ~4 s e forçadas em eventos (susto, colírio, pancada). As pálpebras são placas cor de pele presas à cabeça, com escala vertical de 0 a 1.

## Canais extras

Além dos canais de `applyPose`, o bruxo usa `roll` (inclinação lateral da pelve, `J.hips.rotation.x`) e `lean2` (dobra lateral da coluna).

## Ações já prontas (reaproveitáveis)

| Clipe | O que faz |
| --- | --- |
| `HOOK` | Pisca devagar, olhos acendem, saca a espada das costas em arco e para em guarda |
| `TRIP` | O pé prende, ele cai à frente balançando os braços, dá um passo largo e se recupera |
| `DROP` | Pinga o colírio com piscadas reflexas, olha em volta e trava o olhar num alvo |
| `MUSCLE` | Inspira, faz bíceps duplo com tremor, flexiona de novo enquanto o braço cresce |
| `CHEST` | Mão no peito com respiração lenta |
| `SET1`/`SET2` → corrida → `RECOIL` | Largada, sprint, batida no muro, queda sentado e tontura |
| `CROUCH`/`LAUNCH`/`TUCK`/`LAND`/`SHRUG` | Pulos de degrau e o dar de ombros |
| `LOOP` | Tira o celular do bolso, levanta, leva um susto e recua |

## Melhorias possíveis

- Levar `anim.js` para `common/`, para todos os episódios usarem.
- *Foot planting* com IK de duas articulações, para o pé de apoio não deslizar na caminhada e na corrida.
- Câmera com mola (atraso suave atrás do personagem) e tremor de câmera em eventos.
- Expressões faciais (sobrancelha e boca) ligadas às ações.
- Rotação do pulso nos ciclos e tornozelo com flexão plantar na corrida (hoje o tornozelo só compensa o joelho).
