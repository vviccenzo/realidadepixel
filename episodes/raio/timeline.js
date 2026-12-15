// Episode A — "Um raio saindo da mão?" All numbers trace back to storyboard.md.
import { makeTimeline, K, smooth, clamp, easeIO } from '../../common/core.js';

export const PLATE_X = 2.4;
export const BEAM_FICTION = [3.5, 7.5];           // fiction: open palm beam
export const BEAM_REAL = [21.0, 31.0];            // reality: gauntlet laser
export const GAUNTLET_FROM = 19.5;
export const MICRO = [17.5, 19.5];                // camera inside the muscle fibre
export const MICRO_POS = [50, 0, 0];

const T = makeTimeline({
  DURATION: 45,
  STRETCH: 2,                       // 90 s cut: the 45 s story at half pace (music stays 120 BPM)
  REAL_RATE: 11111,                  // W of chemical power burned to keep a 1.000 W beam (counter)
  MAX_SLOW: 64,
  WATERMARK: '@realidadepixel',
  SPEED_KEYS: [
    { t0: 15.0, t1: 16.0, from: 1, to: 4 },
    { t0: 17.5, t1: 18.0, from: 4, to: 32 },
    { t0: 19.0, t1: 19.5, from: 32, to: 64 },
    { t0: 24.0, t1: 24.5, from: 64, to: 1 },
  ],
  CAMERA: [
    [0, 3.5, K(0.45, 1.15, 0.1, 4.6, 38, 6), K(0.55, 1.2, 0.1, 4.2, 28, 5)],
    [3.5, 8, K(0.95, 1.15, 0.1, 8.4, 22, 6), K(0.95, 1.15, 0.1, 8.0, 8, 6), undefined, 'cut'],
    [8, 10, K(0.05, 1.2, 0.0, 2.6, 38, 6), K(0.05, 1.27, 0.0, 1.35, 30, 4)],
    [10, 15, K(0.05, 1.27, 0.0, 1.35, 30, 4), K(0.1, 1.33, 0.06, 1.4, 62, 8)],
    [15, 17.5, K(0.3, 1.42, 0.17, 1.1, 22, 12), K(0.34, 1.42, 0.17, 0.85, 32, 14)],
    [17.5, 19.5, K(50, 0, 0, 7.0, 18, 8), K(50, 0, 0.1, 4.6, 34, 12)],
    [19.5, 24, K(0.42, 1.42, 0.17, 1.05, 38, 16), K(0.44, 1.42, 0.17, 0.92, 58, 18)],
    [24, 31, K(0.22, 1.15, 0.1, 3.5, 40, 8), K(0.25, 1.15, 0.1, 3.7, 20, 8)],
    [31, 38, K(0.45, 1.0, 0.0, 6.0, 40, 6), K(0.45, 1.0, 0.0, 6.4, 26, 6)],
    [38, 45, K(0.75, 1.0, 0.0, 7.6, 18, 6), K(0.75, 1.0, 0.0, 8.0, 4, 6)],
  ],
  CHAPTERS: [
    { n: 1, t0: 0, t1: 8, q: 'COMO É NA FICÇÃO?', bannerDelay: 3.5 },
    { n: 2, t0: 8, t1: 15, q: 'DE ONDE VIRIA?' },
    { n: 3, t0: 15, t1: 24, q: 'COMO VIRA LUZ?' },
    { n: 4, t0: 24, t1: 31, q: 'QUANTO SE PERDE?' },
    { n: 5, t0: 31, t1: 38, q: 'QUANTO FALTA?' },
    { n: 6, t0: 38, t1: 45, q: 'FUNCIONA?' },
  ],
  TITLE: { t0: 0.0, t1: 3.5, lines: [['UM RAIO SAINDO', false], ['DA SUA MÃO?', true]], sub: 'PRECISARIA DE 28 DE VOCÊ', subT: 0.5, cy: 290 },
  LABELS: [
    { t0: 4.5, t1: 7.5, title: 'RAIO', sub: '1.000 W DE LUZ', anchor: 'beamMid' },
    { t0: 5.0, t1: 7.5, title: 'CHAPA DE AÇO', sub: 'CORTE POR LASER', anchor: 'plate', part: 'targetObj' },
    { t0: 9.0, t1: 14.5, title: 'GORDURA', sub: '14 KG = ~450 MJ', anchor: 'fat' },
    { t0: 10.0, t1: 14.5, title: 'VEIA CAVA', sub: 'LEVA AO CORAÇÃO', anchor: 'cavaHigh' },
    { t0: 11.0, t1: 14.5, title: 'AORTA', sub: 'SAI DO CORAÇÃO', anchor: 'aortaArch' },
    { t0: 15.5, t1: 17.5, title: 'ANTEBRAÇO', sub: 'MÚSCULOS QUE APERTAM', anchor: 'flexMid' },
    { t0: 17.5, t1: 19.5, title: 'MITOCÔNDRIA', sub: 'QUEIMA GORDURA, FAZ ATP', anchor: 'mito' },
    { t0: 20.0, t1: 23.5, title: 'GERADOR', sub: 'APERTO VIRA CORRENTE', anchor: 'gen' },
    { t0: 21.0, t1: 23.5, title: 'LASER', sub: 'CORRENTE VIRA LUZ', anchor: 'emitter' },
  ],
  INFOS: [
    { t0: 5.0, t1: 7.5, lines: ['CORTAR AÇO PEDE', '1.000 W DE LUZ'] },
    { t0: 12.0, t1: 14.5, lines: ['1 KG DE GORDURA', '= ~32 MILHÕES DE J'] },
    { t0: 24.5, t1: 27.5, lines: ['8.333 W DE CALOR', '1 MIN DE RAIO =', '+2 A 2,4 °C NO CORPO'] },
    { t0: 27.5, t1: 31.0, lines: ['NO LASER:', '1.500 W DE CALOR', 'NA SUA MÃO'] },
  ],
  FLOWS: [
    { id: 'beamF', type: 'light', t0: 3.6, t1: 7.5, rate: 1000, anchors: ['palm', 'beamMid', 'plate'], speed: 3 },
    { id: 'blood', type: 'chem', t0: 9.0, t1: 17.5, rate: 11111, anchors: ['fat', 'cavaLow', 'cavaHigh', 'heart', 'aortaArch', 'subcl', 'shoulderA', 'armA', 'foreA'], speed: 0.35 },
    { id: 'capil', type: 'chem', t0: 17.5, t1: 19.5, rate: 11111, anchors: ['cap0', 'cap1', 'mitoIn', 'mito'], speed: 2.2 },
    { id: 'atp', type: 'chem', t0: 17.7, t1: 19.5, rate: 11111, anchors: ['mito', 'mitoOut', 'fib0', 'fib1'], speed: 2.2 },
    { id: 'tendon', type: 'mech', t0: 16.0, t1: 31.0, rate: 2778, anchors: ['flexMid', 'wristT', 'grip', 'gearT', 'gen'], speed: 0.3 },
    { id: 'wire', type: 'elec', t0: 20.5, t1: 31.0, rate: 2500, anchors: ['gen', 'cable', 'emitter'], speed: 0.3 },
    { id: 'beamR', type: 'light', t0: 21.0, t1: 31.0, rate: 1000, anchors: ['emitter', 'beamMidR', 'plate'], speed: 3 },
  ],
  FLOW_REF: 11111, FLOW_DENSITY: 44,
  NODES: [
    { id: 'muscle', t0: 16.0, t1: 31.0, anchor: 'flexMid', outType: 'mech', rows: [['11.111 W QUÍMICA', 'chem'], ['2.778 W MOVIMENTO', 'mech'], ['-8.333 W CALOR', 'heat']], loss: { type: 'heat', puffs: 12 } },
    { id: 'gen', t0: 20.5, t1: 31.0, anchor: 'gen', outType: 'elec', rows: [['2.778 W MOVIMENTO', 'mech'], ['2.500 W ELÉTRICA', 'elec'], ['-278 W CALOR', 'heat']], loss: { type: 'heat', puffs: 1.6 } },
    { id: 'laser', t0: 21.0, t1: 31.0, anchor: 'emitter', outType: 'light', rows: [['2.500 W ELÉTRICA', 'elec'], ['1.000 W LUZ', 'light'], ['-1.500 W CALOR', 'heat']], loss: { type: 'heat', puffs: 5 } },
    { id: 'mitoN', t0: 18.0, t1: 19.5, anchor: 'mito', outType: 'chem', rows: [['GORDURA + O2', 'chem'], ['> ATP', 'chem'], ['+ CALOR', 'heat']], loss: { type: 'heat', puffs: 3 } },
  ],
  GAUGES: [{ t0: 15.0, t1: 17.5 }, { t0: 19.5, t1: 22.0 }, { t0: 24.0, t1: 26.0 }],
  GAP: {
    t0: 31.5, t1: 38.0, title: 'POTÊNCIA (ESCALA LOG)', log: true, min: 10, max: 10000, ticks: [10, 100, 1000, 10000], unit: 'W',
    bars: [{ name: 'O CORPO DÁ', value: 100, color: 'green' }, { name: 'O RAIO PEDE', value: 2778, color: 'red' }],
    ratioText: '28X', compare: '2.778 W = 28 PESSOAS PEDALANDO JUNTAS', compareT: 33.5,
  },
  VERDICT: { t0: 38.5, t1: 45, word: 'NÃO', lines: ['FALTA 28X DE POTÊNCIA', '1 BANANA = 40 S DE RAIO', 'O LIMITE É A POTÊNCIA'] },
  EXTRA_EVENTS: [
    { t: 2.5, type: 'charge', dur: 1.0, what: 'charge' }, { t: BEAM_FICTION[0], type: 'zap', what: 'fiction beam' },
    { t: BEAM_REAL[0], type: 'zap', what: 'gauntlet laser' },
  ],
  HUD: { digits: 5, unit: 'W GASTOS NO RAIO', gaugeLog: [2, 4.3], gaugeUnit: 'W' },
  MUSIC: {
    // D minor: Dm Bb F C
    CHORDS: [[50, [62, 65, 69]], [46, [58, 62, 65]], [41, [57, 60, 65]], [48, [55, 60, 64]]],
    MEL_A: [
      [[0, 81, 1], [1, 77, 0.5], [1.5, 74, 0.5], [2, 77, 1], [3, 81, 1]],
      [[0, 82, 1.5], [1.5, 81, 0.5], [2, 77, 1], [3, 74, 1]],
      [[0, 77, 0.5], [0.5, 81, 0.5], [1, 84, 1], [2, 81, 0.5], [2.5, 77, 0.5], [3, 72, 1]],
      [[0, 76, 1], [1, 79, 1], [2, 84, 1.5], [3.5, 76, 0.5]],
    ],
    MEL_B: [
      [[0, 86, 0.5], [0.5, 84, 0.5], [1, 81, 1], [2, 86, 1.5], [3.5, 84, 0.5]],
      [[0, 82, 1], [1, 86, 1], [2, 89, 2]],
      [[0, 88, 0.5], [0.5, 86, 0.5], [1, 84, 0.5], [1.5, 81, 0.5], [2, 84, 1], [3, 88, 1]],
      [[0, 86, 1.5], [1.5, 84, 0.5], [2, 83, 1], [3, 79, 1]],
    ],
    LAYERS: { arp: [[8, 15], [24, 45]], lead: [[24, 45]], drums: [[15, 24], [31, 45]] },
    INTRO_END: 8, BPM_VIDEO: 120,
  },
});

// persistent budget: available power vs power the beam needs (required grows as the chain is revealed)
T.budgetAt = t => {
  if (t < 8) return null;
  let need = 1000;
  if (t >= 21.5) need = 2500;
  if (t >= 22.0) need = 2778;
  return { label: 'POTÊNCIA', have: 100, need, unit: 'W' };
};
T.legendAt = t => (t < 8 ? ['light'] : t < 16 ? ['chem'] : t < 20.5 ? ['chem', 'mech', 'heat'] : ['chem', 'mech', 'elec', 'light', 'heat']);
T.shellAt = t => (t < 8.5 ? 0 : t < 9.3 ? smooth((t - 8.5) / 0.8) : t < 31 ? 1 : t < 31.8 ? 1 - smooth((t - 31) / 0.8) : 0);

// process layer: muscle buzz whose rate follows the speed track; laser hum while the beam is on
T.makeProcessAudio = SR => {
  let ph = 0, ph2 = 0, xp = 0, yp = 0;
  const a = 1 / (1 + 2 * Math.PI * 80 / SR);
  return t => {
    const slow = T.slowAt(t), fv = 40 / slow;         // muscle fibre firing ~40 Hz, slowed
    ph += fv / SR; ph2 += 110 / SR;
    const x = (ph % 1) < 0.5 ? 1 : -1, y = a * (yp + x - xp); xp = x; yp = y;
    const beam = (t >= 3.5 && t < 7.5) || (t >= 21 && t < 31) ? 1 : 0;
    const body = t >= 9 && t < 31 ? 1 : 0;
    return y * 0.6 * body + (2 * (ph2 % 1) - 1) * 0.35 * beam;
  };
};
export default T;
