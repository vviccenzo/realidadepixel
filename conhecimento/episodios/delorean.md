# DeLorean na vida real (roteiro em `docs/roteiros/delorean.md`)

Pesquisa de 23/12/2026, feita por busca (trechos dos resultados; as páginas não foram abertas por inteiro).

| Fala | Fato | Status | Fonte |
|---|---|---|---|
| 130 cavalos, inox | PRV V6 de 2,85 L, 130 hp; carroceria de aço inox; ~1.233 kg | Conferido | [Wikipedia](https://www.wikipedia.org/wiki/DMC_DeLorean); [Auto-Data](https://www.auto-data.net/en/de-lorean-dmc-12-2.9-v6-132hp-1724) |
| Chega a 142 km/h | Testes: máxima de 105 a 109 mph (169 a 175 km/h). 88 mph = 141,6 km/h | Conferido | [Autozine](https://w.autozine.org/Archive/DeLorean/classic/DeLorean.html); [Motor1](https://www.motor1.com/features/806954/was-the-delorean-bad/) |
| Velocímetro parava em 137 | Regra de 1979 limitava velocímetros a 85 mph (136,8 km/h); a produção fez um falso até 95 | Conferido | [History](https://www.history.com/articles/back-to-the-future-delorean-car) |
| 1,21 GW, mais que um reator | Reator típico: ~1 GW | Conferido | [Energy.gov](https://www.energy.gov/ne/articles/infographic-how-much-power-does-nuclear-reactor-produce) |
| Mais de 12 mil carros | 1,21 GW dividido por (130 x 745,7 W) = 12.482 | Conta | sem link |
| 879 dias, 0,02 s | Gennady Padalka. Obs.: outras fontes dão os 0,02 s a Krikalev (803 dias) | Conferido | [Guinness](https://www.guinnessworldrecords.com/world-records/most-time-spent-in-space); [Gizmodo](https://gizmodo.com/russian-cosmonaut-sets-new-time-travel-record-after-spe-1851225578) |
| 1 ano = 30 anos | Fator 30 pede 99,944% da velocidade da luz | Conta | sem link |
| Hawking e o passado | Conjectura de proteção cronológica (1992): hipótese, não prova | Conferido | [Wikipedia](https://en.wikipedia.org/wiki/Chronology_protection_conjecture); [Phys. Rev. D 46, 603](https://www.doi.org/10.1103/PHYSREVD.46.603) |
| 30 trilionésimos de segundo | 1 h a 141,6 km/h: v2/2c2 x 3600 s = 31 picossegundos (só velocidade, sem gravidade) | Conta | sem link |
| Multa | Um dono de DeLorean foi multado de verdade a 88 mph | Conferido | [Jalopnik](https://jalopnik.com/driver-ticketed-for-going-88-mph-in-his-delorean-1795657005) |

## Direitos sobre o carro
O desenho e o nome **têm dono**; não é domínio público.
- A DeLorean Motor Company (Texas) processou a NBCUniversal em 2022 por marca e trade dress; acordo confidencial em março de 2024: [Justia](https://news.justia.com/delorean-motor-company-and-nbcuniversal-settle-lawsuit-over-back-to-the-future-car/), [RTE](https://www.rte.ie/news/business/2024/0327/1440326-back-to-the-future-delorean-trademark-case-settled/).
- No Brasil, a Lei 9.279, art. 132, IV, permite citar marca em publicação "sem conotação comercial"; o conceito não tem definição fechada: [texto](https://www.admdireito.com.br/legislacao/art/LEI_00092791996-132), [Migalhas](https://www.migalhas.com.br/depeso/352927/os-limites-a-utilizacao-de-marcas-em-pecas-publicitarias).
- Cuidados: desenho próprio em pixel art, sem trecho, música, logo ou nome do filme; não usar o carro em produto, anúncio ou capa patrocinada.

## Decisões do vídeo (23/12/2026)

- Pronúncia: no `voz/roteiro.txt` está "Delórean" de propósito (ver lições aprendidas).

- Pedido do usuário: o carro aparece **com as peças da máquina do tempo do começo ao fim**, inclusive no capítulo 1 (nada de versão de fábrica).
- Arrancada com corte para a traseira (placa e trilhas de fogo), flash azul e placa girando no chão.
- Código em `episodes-2d/delorean/`; `bash render.sh` faz tudo (áudio, 4 partes em paralelo, checagens, mix e medição).
