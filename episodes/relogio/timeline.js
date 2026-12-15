// Episode C — "Um relógio que te vira alienígena?" All numbers trace back to storyboard.md.
import { makeTimeline, K, smooth, clamp } from '../../common/core.js';

// cut length: STRETCH 8/3 + BPM 90 = 120 s; STRETCH 2 + BPM 120 = 90 s
export const CUT = (globalThis.__CUT__ ?? 120) === 90 ? { S: 2, BPM: 120 } : { S: 8 / 3, BPM: 90 };
// the morph lasts exactly 1 s of video, so it is honest under the REAL speed pill
export const PRESS = 2.5, MORPH = [2.5, 2.5 + 1 / CUT.S], UNMORPH = [7.4, 8.2];
export const MICRO_POS = [50, 0, 0];
export const MICRO = [16, 24];

const T = makeTimeline({
  DURATION: 45,
  STRETCH: CUT.S,                    // story beats land every 2 video beats in both cuts
  REAL_RATE: 20000,                  // kW: minimum power to rebuild the body's protein in 1 s (counter)
  MAX_SLOW: 64,
  WATERMARK: '@realidadepixel',
  SPEED_KEYS: [
    { t0: 15.0, t1: 16.0, from: 1, to: 4 },
    { t0: 17.5, t1: 18.0, from: 4, to: 32 },
    { t0: 19.0, t1: 19.5, from: 32, to: 64 },
    { t0: 24.0, t1: 24.5, from: 64, to: 1 },
  ],
  CAMERA: [
    [0, 2.4, K(0.2, 1.15, 0.0, 4.4, 40, 6), K(0.25, 1.2, -0.05, 3.6, 30, 6)],
    [2.4, 8, K(0.25, 1.55, 0.0, 10.4, 34, 6), K(0.25, 1.55, 0.0, 10.0, 16, 6)],
    [8, 10, K(0.328, 1.279, -0.206, 0.4, -55, 46), K(0.328, 1.279, -0.206, 0.36, -68, 50)],
    [10, 15, K(0.328, 1.279, -0.206, 0.36, -68, 50), K(0.328, 1.279, -0.206, 0.32, -100, 44)],
    [15, 16, K(0.328, 1.279, -0.206, 0.32, -100, 44), K(0.33, 1.275, -0.21, 0.2, -100, 44)],
    [16, 24, K(50, 0.3, 0, 26, 18, 8), K(50.6, 0.1, 0, 15, 34, 12), undefined, 'cut'],
    [24, 31, K(0.25, 1.3, 0.0, 6.0, 40, 6), K(0.25, 1.3, 0.0, 6.2, 20, 6)],
    [31, 38, K(0.35, 1.0, 0.0, 5.6, 40, 6), K(0.35, 1.0, 0.0, 6.0, 26, 6)],
    [38, 45, K(0.85, 1.0, 0.0, 7.0, 18, 6), K(0.85, 1.0, 0.0, 7.4, 4, 6)],
  ],
  CHAPTERS: [
    { n: 1, t0: 0, t1: 8, q: 'COMO É NA FICÇÃO?', bannerDelay: 3.5 },
    { n: 2, t0: 8, t1: 15, q: 'DE ONDE VIRIA?' },
    { n: 3, t0: 15, t1: 24, q: 'O QUE TERIA DE MUDAR?' },
    { n: 4, t0: 24, t1: 31, q: 'QUANTO SE PERDE?' },
    { n: 5, t0: 31, t1: 38, q: 'QUANTO FALTA?' },
    { n: 6, t0: 38, t1: 45, q: 'FUNCIONA?' },
  ],
  TITLE: { t0: 0.0, t1: 2.4, lines: [['UM RELÓGIO QUE TE', false], ['VIRA ALIENÍGENA?', true]], sub: 'PEDE 3.000X A BATERIA', subT: 0.5, cy: 290 },
  LABELS: [
    { t0: 4.5, t1: 7.3, title: 'GIGANTE DE CRISTAL', sub: '3 M, 210 KG', anchor: 'giantChest' },
    { t0: 8.8, t1: 10.5, title: 'BATERIA', sub: '~2,2 WH = ~7.800 J', anchor: 'battery' },
    { t0: 10.6, t1: 12.3, title: 'PLACA', sub: 'COMANDA A MUDANÇA', anchor: 'pcb' },
    { t0: 12.4, t1: 14.1, title: 'ANTENA', sub: 'MANDA O SINAL', anchor: 'antenna' },
    { t0: 16.2, t1: 17.7, title: 'NÚCLEO', sub: 'GUARDA O DNA', anchor: 'nucleus' },
    { t0: 17.8, t1: 19.3, title: 'DNA', sub: 'A RECEITA DO CORPO', anchor: 'dnaA' },
    { t0: 19.4, t1: 20.8, title: 'RIBOSSOMO', sub: 'MONTA PROTEÍNA', anchor: 'ribo' },
    { t0: 20.9, t1: 22.2, title: 'MITOCÔNDRIA', sub: 'FAZ ATP', anchor: 'mito' },
  ],
  // guided explanation: one step at a time, numbered caption + a highlight ring on the part being explained
  STEPS: [
    { t0: 8.8, t1: 10.5, n: 1, of: 4, anchor: 'battery', lines: ['A BATERIA GUARDA', 'TODA A ENERGIA:', '~7.800 J (7,8 KJ)'] },
    { t0: 10.6, t1: 12.3, n: 2, of: 4, anchor: 'pcb', lines: ['A PLACA USA ESSA', 'ENERGIA PRA COMANDAR', 'A MUDANÇA'] },
    { t0: 12.4, t1: 14.1, n: 3, of: 4, anchor: 'antenna', lines: ['A ANTENA MANDA', 'O SINAL PRO CORPO', 'INTEIRO'] },
    { t0: 14.2, t1: 15.0, n: 4, of: 4, anchor: null, lines: ['SÓ QUE MUDAR O CORPO', 'É TRABALHO QUÍMICO.', 'VAMOS ENTRAR NELE.'] },
    { t0: 16.2, t1: 17.7, n: 1, of: 5, anchor: 'nucleus', lines: ['CADA CÉLULA TEM', 'UM NÚCLEO COM', 'A RECEITA DO CORPO'] },
    { t0: 17.8, t1: 19.3, n: 2, of: 5, anchor: 'dnaA', lines: ['A RECEITA (DNA) TERIA', 'DE SER REESCRITA EM', '~10 TRILHÕES DELAS'] },
    { t0: 19.4, t1: 20.8, n: 3, of: 5, anchor: 'ribo', lines: ['UMA CÓPIA SAI DO', 'NÚCLEO E O RIBOSSOMO', 'MONTA A PROTEÍNA NOVA'] },
    { t0: 20.9, t1: 22.2, n: 4, of: 5, anchor: 'mito', lines: ['CADA AMINOÁCIDO GASTA', '~5 ATP, FEITOS NA', 'MITOCÔNDRIA'] },
    { t0: 22.3, t1: 23.85, n: 5, of: 5, anchor: 'ribo', lines: ['TUDO ISSO GERA CALOR', 'E PEDE MUITA ENERGIA:', 'VEJA A CONTA ACIMA'] },
  ],
  INFOS: [
    { t0: 5.0, t1: 7.3, lines: ['EM 1 SEGUNDO:', '70 KG > 210 KG'], pos: [6, 420] },
    { t0: 16.0, t1: 17.5, lines: ['4X MAIS LENTO:', '20.000 ÷ 4 = 5.000 KW'] },
    { t0: 22.3, t1: 24.0, lines: ['REFAZER SUA PROTEÍNA', '(10,6 KG) PEDE', '20 A 36 MJ'] },
    { t0: 25.0, t1: 28.0, lines: ['20 A 36 MJ EM 1 S', 'VIRAM CALOR NO CORPO'] },
    { t0: 28.0, t1: 31.0, lines: ['O CORPO CHEGA A 100 °C', 'E FERVE 2 A 10 KG', 'DE ÁGUA'] },
    { t0: 35.5, t1: 38.0, lines: ['E OS +140 KG?', 'CRIAR MASSA (E = MC²)', '= 200 MIL HIROSHIMAS'], pos: [6, 420] },
  ],
  FLOWS: [
    { id: 'batt', type: 'elec', t0: 10.6, t1: 15.0, rate: 1, density: 10, anchors: ['battery', 'pcb', 'antenna'], speed: 0.02 },
    { id: 'signal', type: 'elec', t0: 12.4, t1: 15.5, rate: 1, density: 16, anchors: ['antenna', 'foreL', 'upperL', 'chestH', 'hipsH'], speed: 0.5 },
    { id: 'mrna', type: 'chem', t0: 19.4, t1: 24.0, rate: 1, density: 14, anchors: ['dnaA', 'pore', 'ribo'], speed: 220 },
    { id: 'atp1', type: 'chem', t0: 20.9, t1: 24.0, rate: 1, density: 16, anchors: ['mito', 'ribo'], speed: 220 },
    { id: 'atp2', type: 'chem', t0: 20.9, t1: 24.0, rate: 1, density: 16, anchors: ['mito2', 'ribo'], speed: 220 },
    { id: 'protein', type: 'chem', t0: 19.8, t1: 24.0, rate: 1, density: 10, anchors: ['ribo', 'chainOut'], speed: 120 },
  ],
  FLOW_REF: 1, FLOW_DENSITY: 12,
  NODES: [
    { id: 'watchN', noBox: true, t0: 10.0, t1: 15.0, anchor: 'antenna', outType: 'elec', rows: [['BATERIA > PLACA', 'elec'], ['SINAL > CORPO', 'elec']] },
    { id: 'ribo', noBox: true, t0: 22.3, t1: 24.0, anchor: 'ribo', outType: 'chem', rows: [['~5 ATP / AMINOÁCIDO', 'chem'], ['PROTEÍNA NOVA', 'chem'], ['+ CALOR', 'heat']], loss: { type: 'heat', puffs: 600 } },
    { id: 'body', t0: 25.5, t1: 31.0, anchor: 'chestH', prefer: 'side', outType: 'heat', rows: [['20 A 36 MJ EM 1 S', 'chem'], ['QUASE TUDO > CALOR', 'heat']], loss: { type: 'heat', puffs: 300 } },
  ],
  GAUGES: [],
  GAP: {
    t0: 32.0, t1: 38.0, title: 'ENERGIA (LINHA = 10X)', log: true, min: 1, max: 100000, ticks: [1, 10, 100, 1000, 10000, 100000], unit: 'KJ',
    bars: [{ name: 'O RELÓGIO TEM', value: 7.8, label: '7,8 KJ', color: 'green' }, { name: 'A MUDANÇA PEDE', value: 20000, label: '20.000 KJ+', color: 'red' }],
    ratioText: '~3.000X', compare: '20 MJ = ~0,6 L DE GASOLINA EM 1 S', compareT: 35.0,
    ladder: { t0: 33.5, step: 0.38, from: 7.8, mult: [10, 10, 10, 20000 / 7800], labels: ['X10', 'X10', 'X10', 'X2,6'] },
  },
  VERDICT: { t0: 38.5, t1: 45, word: 'NÃO', lines: ['FALTA 3.000X OU MAIS', 'E O CALOR TE FERVE', 'O RELÓGIO NÃO DÁ CONTA'] },
  EXTRA_EVENTS: [{ t: 1.8, type: 'charge', dur: 0.7, what: 'charge' }, { t: PRESS, type: 'zap', what: 'press' }, { t: UNMORPH[0], type: 'rise', what: 'back to human' },
    ...[0, 1, 2].map(i => ({ t: 5.25 + i * 0.45 + 0.28, type: 'thunk', what: 'crate' })),
    ...[0, 1, 2, 3].map(i => ({ t: 33.5 + i * 0.38 + 0.27, type: 'tick', what: 'x10 step' })),
    { t: 25.3, type: 'rise', what: 'thermometer' },
    ...[14.2, 22.3].map(t => ({ t: t + 0.05, type: 'blip', what: 'step' }))],
  HUD: { digits: 5, unit: 'KW MÍN. P/ MUDAR', gaugeLog: [2, 4.5], gaugeUnit: 'KW' },
  MUSIC: {
    // F major: F C Dm Bb
    CHORDS: [[41, [57, 60, 65]], [48, [55, 60, 64]], [50, [57, 62, 65]], [46, [58, 62, 65]]],
    MEL_A: [
      [[0, 77, 1], [1, 81, 0.5], [1.5, 79, 0.5], [2, 77, 1], [3, 72, 1]],
      [[0, 76, 1.5], [1.5, 79, 0.5], [2, 84, 1], [3, 79, 1]],
      [[0, 81, 0.5], [0.5, 77, 0.5], [1, 74, 1], [2, 77, 0.5], [2.5, 81, 0.5], [3, 86, 1]],
      [[0, 82, 1], [1, 81, 1], [2, 77, 1.5], [3.5, 74, 0.5]],
    ],
    MEL_B: [
      [[0, 84, 0.5], [0.5, 86, 0.5], [1, 89, 1], [2, 84, 1], [3, 81, 1]],
      [[0, 79, 1], [1, 84, 0.5], [1.5, 83, 0.5], [2, 79, 2]],
      [[0, 86, 1], [1, 84, 0.5], [1.5, 81, 0.5], [2, 77, 1], [3, 81, 1]],
      [[0, 82, 1.5], [1.5, 84, 0.5], [2, 86, 1], [3, 89, 1]],
    ],
    LAYERS: { arp: [[8, 15], [24, 45]], lead: [[24, 45]], drums: [[15, 24], [31, 45]] },
    INTRO_END: 8, BPM_VIDEO: CUT.BPM,
  },
});
T.budgetAt = t => {
  if (t < 8) return null;
  if (t < 22.3) return { label: 'ENERGIA', have: 7.8, need: 0, unit: 'KJ', text: '7,8 KJ / ?' };
  return { label: 'ENERGIA', have: 7.8, need: 20000, unit: 'KJ', text: '7,8 / 20.000+ KJ' };
};
T.legendAt = t => (t < 8 ? ['light'] : t < 16.5 ? ['elec'] : ['elec', 'chem', 'heat']);
T.shellAt = () => 0;
// process layer: watch whine at the press; ribosome ticking whose rate follows the speed track
T.makeProcessAudio = SR => {
  let ph = 0, xp = 0, yp = 0;
  const a = 1 / (1 + 2 * Math.PI * 80 / SR);
  return t => {
    const fv = 30 / T.slowAt(t); ph += fv / SR;
    const x = (ph % 1) < 0.5 ? 1 : -1, y = a * (yp + x - xp); xp = x; yp = y;
    const on = t >= 16 && t < 24 ? 1 : 0, morph = t >= 2.5 && t < 3.5 ? 1 - (t - 2.5) : 0;
    return y * 0.6 * on + Math.sin(t * 2 * Math.PI * (300 + 900 * (t - 2.5))) * 0.3 * morph;
  };
};
export default T;
