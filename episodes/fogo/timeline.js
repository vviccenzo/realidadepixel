// Episode "fogo" (reel): "E se você soltasse fogo pelas mãos?"
// Numbers (see storyboard.md): handheld flamethrower ~1,13 L in ~24 s = ~47 mL/s of gasoline (34,2 MJ/L) = ~1,6 MW.
// 10 s of fire = ~0,47 L = ~16 MJ. Body making fuel with 100 W spare: ~10 mL/h -> ~45 h for 10 s; ~16.000X too slow.
// Skin damage starts ~45 °C and is near instant at ~72 °C; a flame is well over 1.000 °C.
// Bombardier beetle: ~100 °C spray, 368-735 pulses per second (pauses let it cool).
import { makeTimeline, K } from '../../common/core.js';

export const MORPH = [99, 99.5], UNMORPH = [99.6, 99.9], MICRO_POS = [50, 0, 0], MICRO = [99, 99.5];
export const B = {
  aim: [1.1, 2.0], fire: [2.0, 3.1], hook: [3.1, 5.0], rewind: [5.0, 6.3], into: [6.0, 6.8], x2d: [6.8, 29.6],
  gland: [7.0, 9.6],      // a fictional fuel gland in the palm
  beetle: [9.6, 12.4],    // nature does a version: the bombardier beetle
  fuel: [12.4, 15.4],     // fat -> blood -> gland makes fuel
  rate: [15.4, 18.6],     // 10 s of fire = 0,5 L; making it takes ~2 days
  what: [18.6, 24.0],     // "se tivesse o combustível": it ignites at the palm, skin burns
  freeze: [24.0, 27.0], back: [27.0, 28.0], real: [28.0, 29.6], out: [29.4, 30.2], after: [30.2, 34.0], end: [34.0, 37],
};
const T = makeTimeline({
  STYLE: 'reel', DURATION: 37, STRETCH: 1, REAL_RATE: 1600, MAX_SLOW: 64, WATERMARK: '@realidadepixel',
  SPEED_KEYS: [],
  CAMERA: [
    [0, 1.1, K(0.1, 1.25, 0.0, 2.6, 70, 4), K(0.1, 1.25, 0.0, 2.3, 60, 4)],
    [1.1, 3.1, K(0.75, 1.1, 0.0, 6.4, 30, 6), K(0.85, 1.1, 0.0, 6.8, 22, 6)],
    [3.1, 5.0, K(0.2, 0.8, 0.0, 3.2, 55, 12), K(0.2, 0.8, 0.0, 2.9, 45, 12), undefined, 'cut'],
    [5.0, 6.35, K(0.15, 0.85, 0.0, 2.6, 55, 12), K(0.35, 1.18, 0.18, 0.5, 40, 10)],
    [6.35, 30.2, K(0.35, 1.18, 0.18, 0.5, 40, 10), K(0.35, 1.18, 0.18, 0.45, 40, 10)],
    [30.2, 31.4, K(0.75, 1.1, 0.0, 6.4, 30, 6), K(0.8, 1.1, 0.0, 6.4, 24, 6)],
    [31.4, 37, K(0.1, 1.25, 0.0, 2.8, 68, 5), K(0.1, 1.25, 0.0, 3.0, 56, 5), undefined, 'cut'],
  ],
  CHAPTERS: [{ n: 1, t0: 0, t1: 37, q: '' }], TITLE: { t0: 0, t1: 0, lines: [] },
  LABELS: [], INFOS: [], FLOWS: [], NODES: [], GAUGES: [],
  VERDICT: { t0: 24.0, t1: 27.0, word: '', lines: [] },
  EXTRA_EVENTS: [
    { t: 1.3, type: 'charge', dur: 0.7, what: 'charge' }, { t: B.fire[0], type: 'zap', what: 'ignite' },
    { t: B.hook[0], type: 'whoosh', what: 'ff' }, { t: 3.3, type: 'powerdown', what: 'ouch' },
    { t: B.rewind[0], type: 'powerdown', what: 'rewind' }, { t: B.into[0], type: 'whoosh', what: 'zoom in' },
    { t: 7.1, type: 'thunk', what: 'gland' }, { t: 9.7, type: 'whoosh', what: 'beetle' },
    ...Array.from({ length: 16 }, (_, i) => ({ t: 10.2 + i * 0.12, type: 'tick', what: 'pulse' })),
    { t: 12.5, type: 'flow', flow: 'chem', what: 'fuel' }, { t: 15.5, type: 'blip', what: 'bottle' }, { t: 17.0, type: 'tick', what: 'clock' },
    { t: 18.7, type: 'zap', what: 'ignite' }, { t: 20.2, type: 'rise', what: 'heat' },
    { t: 24.0, type: 'stamp', what: 'freeze' }, { t: 24.7, type: 'thunk', what: 'num2' }, { t: 25.4, type: 'stamp', what: 'falta' }, { t: 26.1, type: 'blip', what: 'twist' },
    { t: 27.0, type: 'powerdown', what: 'rewind' }, { t: 28.2, type: 'whoosh', what: 'beetle again' },
    { t: B.out[0], type: 'whoosh', what: 'zoom out' }, { t: 30.9, type: 'blip', what: 'nothing' }, { t: B.end[0], type: 'thunk', what: 'end' },
  ],
  TAGS: [
    { t0: 0.3, t1: 1.1, text: 'HUMANO COMUM', at: ['3d', 'chestH'], side: 'ur' },
    { t0: 1.3, t1: 2.0, text: 'FOGO PELAS MÃOS?', at: ['3d', 'palmR'], side: 'ur' },
    { t0: 3.4, t1: 4.9, text: 'MÃOS QUEIMADAS', at: ['3d', 'palmR'], side: 'ur' },
    { t0: 7.2, t1: 9.6, text: 'GLÂNDULA (INVENTADA)', at: ['2d', 'gland'], side: 'ur' },
    { t0: 10.0, t1: 11.2, text: 'BESOURO-BOMBARDEIRO', at: ['2d', 'beetle'], side: 'ur' },
    { t0: 11.2, t1: 12.4, text: '100 °C, 500 JATOS/S', at: ['2d', 'spray'], side: 'ur' },
    { t0: 12.6, t1: 15.3, text: 'GORDURA VIRA COMBUSTÍVEL', at: ['2d', 'gland'], side: 'ur' },
    { t0: 15.5, t1: 17.0, text: '10 S DE FOGO = 0,5 L', at: ['2d', 'bottle'], side: 'ur' },
    { t0: 17.0, t1: 18.6, text: 'FABRICAR: ~2 DIAS', at: ['2d', 'clock'], side: 'ur' },
    { t0: 19.0, t1: 20.6, text: 'CHAMA: +1.000 °C', at: ['2d', 'flame'], side: 'ur' },
    { t0: 20.8, t1: 22.4, text: 'PELE: QUEIMA A 72 °C', at: ['2d', 'skin'], side: 'ur' },
    { t0: 22.5, t1: 23.9, text: 'QUEIMADURA', at: ['2d', 'skin'], side: 'ul' },
    { t0: 28.1, t1: 29.4, text: 'PULSOS PRA ESFRIAR', at: ['2d', 'spray'], side: 'ur' },
    { t0: 30.6, t1: 31.4, text: 'NADA', at: ['3d', 'palmR'], side: 'ur' },
    { t0: 32.0, t1: 33.8, text: 'SÓ O BESOURO CONSEGUE', at: ['3d', 'chestH'], side: 'ur' },
  ],
  PILLS: [
    { t0: 3.1, t1: 5.0, icon: 'ff', text: '1 SEGUNDO DEPOIS' },
    { t0: 5.0, t1: 6.8, icon: 'rw', text: 'VOLTA' },
    { t0: 6.8, t1: 18.6, icon: 'play', text: 'DENTRO DA MÃO' },
    { t0: 18.6, t1: 24.0, icon: 'play', text: 'SE TIVESSE O COMBUSTÍVEL', temp: [37, 1000] },
    { t0: 24.0, t1: 27.0, icon: 'pause', text: 'PAUSA' },
    { t0: 27.0, t1: 28.0, icon: 'rw', text: 'REAL' },
    { t0: 28.0, t1: 29.6, icon: 'play', text: 'REAL' },
    { t0: 30.2, t1: 34.0, icon: 'play', text: 'REAL' },
  ],
  BIG: [
    ['O FOGO GASTA', '50 ML/S', 'white', 3],
    ['SEU CORPO FARIA', '~10 ML/H', 'gold', 3],
    ['FALTA', '16.000X', 'red', 4],
    ['E A PELE QUEIMA A 72 °C', '', 'cream', 2],
  ],
  END: ['FICÇÃO CIENTÍFICA', 'NA VIDA REAL', '@realidadepixel'],
  HUD: { digits: 5, unit: '', gaugeLog: [2, 4.5], gaugeUnit: 'KW' },
  MUSIC: {
    // E minor: Em C G D
    CHORDS: [[40, [55, 59, 64]], [48, [55, 60, 64]], [43, [55, 59, 62]], [50, [57, 62, 66]]],
    MEL_A: [
      [[0, 76, 1], [1, 79, 0.5], [1.5, 78, 0.5], [2, 76, 1], [3, 71, 1]],
      [[0, 72, 1.5], [1.5, 76, 0.5], [2, 79, 1], [3, 76, 1]],
      [[0, 74, 0.5], [0.5, 71, 0.5], [1, 67, 1], [2, 71, 0.5], [2.5, 74, 0.5], [3, 79, 1]],
      [[0, 78, 1], [1, 76, 1], [2, 74, 1.5], [3.5, 69, 0.5]],
    ],
    MEL_B: [
      [[0, 83, 0.5], [0.5, 84, 0.5], [1, 83, 1], [2, 79, 1], [3, 76, 1]],
      [[0, 79, 1], [1, 84, 0.5], [1.5, 83, 0.5], [2, 79, 2]],
      [[0, 83, 1], [1, 79, 0.5], [1.5, 78, 0.5], [2, 74, 1], [3, 79, 1]],
      [[0, 78, 1.5], [1.5, 79, 0.5], [2, 81, 1], [3, 83, 1]],
    ],
    LAYERS: { arp: [[6.8, 18.6], [27, 37]], lead: [[18.6, 24]], drums: [[0, 3.1], [18.6, 24]] },
    INTRO_END: 0, BPM_VIDEO: 116,
  },
});
T.budgetAt = () => null; T.legendAt = () => []; T.shellAt = () => 0;
// process layer: the roar of the flame (filtered noise) and the beetle's pulses
T.makeProcessAudio = SR => {
  let s = 99, lp = 0, lp2 = 0;
  const rnd = () => ((s = (s * 1103515245 + 12345) >>> 0) / 4294967296) * 2 - 1;
  return t => {
    const fire = (t >= B.fire[0] && t < B.fire[1]) || (t >= 18.8 && t < 24) ? 1 : 0;
    const n = rnd(); lp += 0.06 * (n - lp); lp2 += 0.3 * (n - lp2);
    const beetle = t >= 10.1 && t < 12.4 ? (Math.sin(t * 2 * Math.PI * 9) > 0.6 ? 1 : 0) : 0;
    return fire * (lp * 1.6 + lp2 * 0.15 * (0.6 + 0.4 * Math.sin(t * 37))) + beetle * lp2 * 0.5;
  };
};
export default T;
