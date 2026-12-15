# Estudo: animação do personagem (composição, anatomia e rig)

Pesquisado em 15/12/2026. A versão editável está no doc [Estudo: animação do personagem](https://claude.ai/artifact/HzwBVVHSCKTpWvfTrLJiyp).

O bruxo travava porque não tinha animação, só poses paradas misturadas em linha reta, com o corpo todo mudando ao mesmo tempo. A versão nova anima como fazem os animadores de cinema e de jogos: ações com quadros-chave e antecipação, articulações em cadeia, molas que passam do ponto e voltam, "parado vivo" e limites anatômicos.

| Antes | Agora |
| --- | --- |
| Pose parada com 1% de respiração | Respiração no peito e nos ombros, troca de peso entre as pernas, olhar que vagueia, piscadas a cada 3 a 5 s |
| Mistura direta de pose em 0,2 a 0,5 s | Ações com 4 a 8 quadros-chave, cada um com sua curva |
| Todas as articulações juntas | Quadril → tronco → ombro → cotovelo → mão, com 1 a 4 quadros de atraso |
| Sem inércia | Molas com amortecimento em cada articulação |
| Caminhada e corrida improvisadas | Ciclos com contato, descida, passagem e subida; corrida com fase no ar |
| Ângulos sem limite | Limites anatômicos da tabela clínica |

## 1. Princípios de animação

Os 12 princípios vêm de Frank Thomas e Ollie Johnston, animadores da Disney, no livro *The Illusion of Life* (1981). Valem para 3D e para jogos ([Adobe](https://www.adobe.com/creativecloud/animation/discover/principles-of-animation.html), [Game Developer](https://www.gamedeveloper.com/production/the-12-principles-of-animation-in-video-games)).

| Princípio | O que diz | Como entra no código |
| --- | --- | --- |
| Antecipação | Um movimento pequeno, ao contrário, prepara a ação e avisa o público | Recuo antes de sacar, agachar antes de pular, inspirar antes de flexionar |
| Sobreposição e *follow-through* | Partes do corpo se movem em ritmos diferentes e seguem depois que o corpo para ([Wikipedia](https://en.wikipedia.com/wiki/Timing_(animation))) | Atraso em cadeia + molas nas pontas |
| *Slow in / slow out* | Acelera ao sair e freia ao chegar | Curva por quadro-chave (`io`, `out`, `in`, `back`, `snap`) |
| Arcos | Membros se movem em arco | Quadros de passagem (mão por cima do ombro, pé sobe antes de avançar) |
| Ação secundária e *timing* | Gestos menores dão vida; o número de quadros define o peso | Parado vivo; poucas frações de segundo nas ações fortes |
| Pose a pose | Quadros-chave + intermediários supervisionados | Clipes de quadros-chave, sem mistura direta |

## 2. Anatomia: limites e equilíbrio

Valores clínicos de referência ([Physiopedia](https://www.physio-pedia.com/Range_of_Motion_Normative_Values), [WikEM](https://wikem.org/wiki/Range_of_motion_by_joint)). O estudo do CDC mediu 674 pessoas sem problemas articulares ([CDC](https://archive.cdc.gov/www_cdc_gov/ncbddd/jointrom/index.html)).

| Articulação | Movimento | Graus |
| --- | --- | --- |
| Ombro | Flexão / extensão / abdução | 180 / 50 / 180 |
| Cotovelo | Flexão | 140–150 |
| Quadril | Flexão / extensão | 100–130 / 30 |
| Joelho | Flexão | 150 |
| Tornozelo | Flexão plantar / dorsiflexão | 40 / 30 |
| Pescoço | Rotação para cada lado | 70 |

- **Equilíbrio:** uma pose é estável quando a vertical do centro de gravidade cai dentro da base de apoio ([Animator Island](https://www.animatorisland.com/principles-of-animation-physics-part-4/)). Esse centro fica perto do umbigo. Fora da base o corpo cai; é isso que vende o tropeço e a corrida.
- **Contrapposto:** uma perna segura quase todo o peso e quadril e ombros inclinam em sentidos opostos ([Animator Island](https://www.animatorisland.com/?p=1732), [Animation Mentor](https://www.animationmentor.com/?p=96066)). Pose simétrica parece morta.

## 3. Caminhada, corrida e pulo

- **Caminhada (Richard Williams, *The Animator's Survival Kit*):** contato, descida, passagem e subida por passo, oito poses por ciclo ([Univ. de Washington](https://courses.cs.washington.edu/courses/cse464/11wi/assignments/assignment4), [Wikipedia](https://en.wikipedia.org/wiki/Walk_cycle)). A cabeça faz um arco de cima para baixo, e quadril, tronco e braços acompanham.
- **Corrida:** tem fase no ar ([anim.works](https://anim.works/?p=32499)). O pé toca embaixo do corpo, o tronco inclina mais quanto mais rápido. Referência: 8 quadros por passada a 24 fps; 6 num sprint.
- **Pulo:** neutro → antecipação (agachar) → extensão → ar → contato → amortecimento → neutro ([Ulster](https://blogs.ulster.ac.uk/scottmoore/?p=1897), [Animation Mentor](https://www.animationmentor.com/blog/tutorial-animate-a-jump-and-land/)).

| Movimento | Tempo no bruxo (30 fps) |
| --- | --- |
| Passo de caminhada | 0,5 s (15 quadros) |
| Passada de sprint | ~0,23 s, com fase no ar |
| Pulo de degrau | 0,15 s agachando, 0,42 s no ar, 0,15 s amortecendo, 0,3 s recuperando |

## 4. Rig procedural

1. **Quadros-chave com curvas próprias** substituem a mistura direta.
2. **Quebra sucessiva das articulações:** ombro, cotovelo, pulso e dedos, um depois do outro ([Brian Lemay](https://brianlemay.com/Pages/animationschool/animation/1stsemesteranimation/successivebreaking.html)). Mover tudo junto é o *twinning* robótico ([Vectree](https://vectree.io/c/follow-through-and-overlapping-action)). Atrasos: tronco → ombros 1–2 quadros, ombros → cotovelos 2–3, cotovelos → mãos 2–3 ([RebusFarm](https://rebusfarm.net/blog/follow-through-and-overlapping-action-the-animation-principle-that-prevents-stiff-motion)).
3. **Molas com amortecimento** (controlador PD, [Tan, Liu e Turk](https://www.cc.gatech.edu/%7Eturk/my_papers/stable_pd.pdf)). O amortecimento crítico chega rápido sem oscilar ([Unreal](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GameplayCameras/FCriticalDamper?lang=en-US)); com menos amortecimento a mola passa do ponto, que é o *follow-through*.
4. **Parado vivo em canais:** respiração, troca de peso, olhar (olhos lideram, cabeça segue) e mãos ([Unreal Forums](https://forums.unrealengine.com/t/araz-creates-idle-weaver-procedural-npc-motion-and-behaviour-system/2839748)). Os braços acompanham o peito com atraso ([AnimSchool](https://blog.animschool.edu/tag/animated-breathing/)).
5. **Piscadas:** 16 a 20 por minuto, de 100 a 400 ms cada ([arXiv](https://arxiv.org/pdf/2511.02689)).
6. **Pés no chão (*foot planting*):** ajustar a altura do quadril para o pé de apoio tocar o chão ([ozz-animation](https://guillaumeblanc.github.io/ozz-animation/samples/foot_ik)). Ainda não implementado (é uma melhoria possível).
7. **Limites anatômicos** aplicados por último.

## 5. Composição no vertical 9:16

- O 9:16 é uma linguagem própria, não um corte do 16:9 ([StudioBinder](https://www.studiobinder.com/blog/vertical-video/)). A regra dos terços vale, mas com o assunto mais puxado para o centro ([Cursa](https://cursa.app/en/page/mobile-composition-framing-and-safe-zone-design)).
- O assunto principal ocupa a faixa do meio, de 30% a 70% da altura ([DEV Community](https://dev.to/cartney/vertical-video-composition-for-drama-4-rules-they-dont-teach-c0l)).
- Deixe espaço na direção do movimento ([Influencers Time](https://www.influencers-time.com/master-vertical-video-framing-for-engaging-mobile-content/)).
- A interface das redes cobre a parte de baixo e a direita ([Tella](https://www.tella.com/docs/help/editing/social-safe-zones)).
