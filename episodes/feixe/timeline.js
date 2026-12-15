// Episode "feixe" (reel): "E se um humano disparasse um raio de energia pelas mãos?"
// Numbers (see storyboard.md): boulder 1 m³ of granite; hard-rock powder factor 0,7-0,8 kg/m³ x ANFO 3,7 MJ/kg = 2,6-3,0 MJ
// -> beam of 1 s = ~3.000 kW. Human peak ~2 kW (elite sprint ~1,9 kW) -> 1.500X. Muscle 25 % -> 12 MJ chemical, 9 MJ heat
// -> +37 °C (c = 3,47 kJ/kg·°C, 70 kg) -> 74 °C. Fat 14 kg x 32 MJ/kg = 448 MJ -> ~37 beams. All ATP in the body: 8-25 kJ.
import { makeTimeline, K } from '../../common/core.js';

export const MORPH = [99, 99.5], UNMORPH = [99.6, 99.9], MICRO_POS = [50, 0, 0], MICRO = [99, 99.5];
export const BOULDER = [3.3, 0, 0];
export const B = {
  aim: [1.2, 2.2],       // raises the arm, braces it, charge glow
  fire: [2.2, 3.1],      // beam
  boom: 2.75,            // boulder explodes
  hook: [3.1, 5.0],      // ⏩ 1 s later: 74 °C, on his knees
  rewind: [5.0, 6.3],
  into: [6.0, 6.8],
  x2d: [6.8, 29.6],
  fat: [7.2, 10.4],
  blood: [10.4, 12.0],
  mito: [12.0, 13.6],    // zoomed on one fibre
  atp: [13.6, 15.2],
  muscle: [15.2, 16.8],
  limit: [16.8, 18.6],   // the bottleneck: ~2 kW, top speed
  what: [18.6, 24.0],    // ▶ "se tivesse energia": 3.000 kW, heat, the muscle cooks
  freeze: [24.0, 27.0],
  back: [27.0, 28.0],
  real: [28.0, 29.6],
  out: [29.4, 30.2],
  after: [30.2, 34.0],   // tries again: nothing
  end: [34.0, 37],
};

const T = makeTimeline({
  STYLE: 'reel', DURATION: 37, STRETCH: 1,
  REAL_RATE: 3000, MAX_SLOW: 64, WATERMARK: '@realidadepixel',
  SPEED_KEYS: [],
  CAMERA: [
    [0, 1.2, K(0.1, 1.3, 0.0, 2.6, 72, 4), K(0.1, 1.3, 0.0, 2.3, 60, 4)],                  // medium: the hero, detailed
    [1.2, 2.25, K(1.4, 1.3, 0.3, 7.6, -90, 9), K(1.6, 1.3, 0.3, 7.2, -87, 8)],             // over the shoulder: aim
    [2.25, 3.1, K(1.7, 0.95, 0.0, 6.4, -58, 7), K(1.7, 0.95, 0.0, 6.8, -50, 7), undefined, 'cut'],   // the blast
    [3.1, 5.0, K(0.2, 0.72, 0.0, 3.2, 38, 9), K(0.2, 0.72, 0.0, 2.9, 30, 9), undefined, 'cut'],  // 1 s later: kneeling, 74 °C
    [5.0, 6.35, K(0.15, 0.9, 0.0, 2.8, 60, 10), K(0.08, 1.2, 0.2, 0.55, 10, 8)],            // rewind, push into the upper arm
    [6.35, 30.2, K(0.08, 1.2, 0.2, 0.55, 10, 8), K(0.08, 1.2, 0.2, 0.5, 10, 8)],
    [30.2, 31.6, K(1.4, 1.3, 0.3, 7.6, -90, 9), K(1.6, 1.3, 0.3, 7.6, -87, 8)],
    [31.6, 37, K(0.1, 1.3, 0.0, 2.9, 70, 5), K(0.1, 1.3, 0.0, 3.1, 56, 5), undefined, 'cut'],
  ],
  CHAPTERS: [{ n: 1, t0: 0, t1: 37, q: '' }],
  TITLE: { t0: 0, t1: 0, lines: [] },
  LABELS: [], INFOS: [], FLOWS: [], NODES: [], GAUGES: [],
  VERDICT: { t0: 24.0, t1: 27.0, word: '', lines: [] },
  EXTRA_EVENTS: [
    { t: 1.3, type: 'charge', dur: 0.9, what: 'charge' }, { t: B.fire[0], type: 'zap', what: 'fire' }, { t: B.boom, type: 'stamp', what: 'boom' },
    { t: B.hook[0], type: 'whoosh', what: 'ff' }, { t: 3.3, type: 'rise', what: 'heat' },
    { t: B.rewind[0], type: 'powerdown', what: 'rewind' }, { t: B.into[0], type: 'whoosh', what: 'zoom in' },
    { t: 10.5, type: 'flow', flow: 'chem', what: 'blood' }, { t: 12.0, type: 'whoosh', what: 'fibre' },
    ...[13.8, 14.1, 14.4, 14.7, 15.0].map(t => ({ t, type: 'tick', what: 'atp' })),
    ...[15.4, 15.8, 16.2].map(t => ({ t, type: 'thunk', what: 'contract' })),
    { t: 17.0, type: 'powerdown', what: 'limit' },
    { t: 18.7, type: 'rise', what: 'flood' }, { t: 20.2, type: 'rise', what: 'heat' },
    ...[19.2, 19.45, 19.7, 19.95, 20.2, 20.45, 20.7].map(t => ({ t, type: 'thunk', what: 'spasm' })),
    { t: 24.0, type: 'stamp', what: 'freeze' }, { t: 24.7, type: 'thunk', what: 'num2' }, { t: 25.4, type: 'stamp', what: 'falta' }, { t: 26.1, type: 'blip', what: 'twist' },
    { t: 27.0, type: 'powerdown', what: 'rewind' },
    { t: B.out[0], type: 'whoosh', what: 'zoom out' }, { t: 30.9, type: 'blip', what: 'puff' }, { t: B.end[0], type: 'thunk', what: 'end' },
  ],
  TAGS: [
    { t0: 0.3, t1: 1.2, text: 'HUMANO COMUM', at: ['3d', 'chestH'], side: 'ur' },
    { t0: 1.4, t1: 2.2, text: 'RAIO DE ENERGIA?', at: ['3d', 'palmR'], side: 'ul' },
    { t0: 3.4, t1: 4.9, text: '74 °C', at: ['3d', 'chestH'], side: 'ur' },
    { t0: 7.4, t1: 8.9, text: 'GORDURA', at: ['2d', 'fat'], side: 'ur' },
    { t0: 8.9, t1: 10.4, text: '14 KG = 450 MJ', at: ['2d', 'fat'], side: 'ur' },
    { t0: 10.6, t1: 12.0, text: 'SANGUE', at: ['2d', 'blood'], side: 'ur' },
    { t0: 12.4, t1: 13.7, text: 'MITOCÔNDRIA', at: ['2d', 'mito'], side: 'ur' },
    { t0: 13.8, t1: 15.2, text: 'ATP', at: ['2d', 'atp'], side: 'dr' },
    { t0: 15.3, t1: 16.8, text: 'MÚSCULO', at: ['2d', 'fibre'], side: 'ur' },
    { t0: 17.0, t1: 18.6, text: 'MÁXIMO: ~2 KW', at: ['2d', 'mito2'], side: 'ur' },
    { t0: 19.4, t1: 20.8, text: '3.000 KW', at: ['2d', 'fibre2'], side: 'ur' },
    { t0: 20.9, t1: 22.2, text: 'CALOR', at: ['2d', 'fibre2'], side: 'ul' },
    { t0: 22.3, t1: 23.9, text: 'COZINHANDO', at: ['2d', 'fibre2'], side: 'ur' },
    { t0: 28.1, t1: 29.4, text: 'TEM ENERGIA', at: ['2d', 'fat'], side: 'ur' },
    { t0: 30.7, t1: 31.6, text: 'NADA', at: ['3d', 'palmR'], side: 'ul' },
    { t0: 32.0, t1: 33.8, text: 'FALTA POTÊNCIA', at: ['3d', 'chestH'], side: 'ur' },
  ],
  PILLS: [
    { t0: 3.1, t1: 5.0, icon: 'ff', text: '1 SEGUNDO DEPOIS' },
    { t0: 5.0, t1: 6.8, icon: 'rw', text: 'VOLTA' },
    { t0: 6.8, t1: 18.6, icon: 'play', text: 'CÂMERA LENTA' },
    { t0: 18.6, t1: 24.0, icon: 'play', text: 'SE TIVESSE ENERGIA', temp: [37, 74] },
    { t0: 24.0, t1: 27.0, icon: 'pause', text: 'PAUSA' },
    { t0: 27.0, t1: 28.0, icon: 'rw', text: 'REAL' },
    { t0: 28.0, t1: 29.6, icon: 'play', text: 'REAL' },
    { t0: 30.2, t1: 34.0, icon: 'play', text: 'REAL' },
  ],
  BIG: [
    ['O RAIO PEDE', '3.000 KW', 'white', 3],
    ['SEU CORPO DÁ', '~2 KW', 'gold', 3],
    ['FALTA', '1.500X', 'red', 4],
    ['SUA GORDURA DARIA 37 RAIOS', '', 'cream', 2],
  ],
  END: ['FICÇÃO CIENTÍFICA', 'NA VIDA REAL', '@realidadepixel'],
  HUD: { digits: 5, unit: '', gaugeLog: [2, 4.5], gaugeUnit: 'KW' },
  MUSIC: {
    // D minor: Dm Bb F C
    CHORDS: [[38, [57, 62, 65]], [46, [58, 62, 65]], [41, [57, 60, 65]], [48, [55, 60, 64]]],
    MEL_A: [
      [[0, 74, 1], [1, 77, 0.5], [1.5, 76, 0.5], [2, 74, 1], [3, 69, 1]],
      [[0, 70, 1.5], [1.5, 74, 0.5], [2, 77, 1], [3, 74, 1]],
      [[0, 72, 0.5], [0.5, 69, 0.5], [1, 65, 1], [2, 69, 0.5], [2.5, 72, 0.5], [3, 77, 1]],
      [[0, 76, 1], [1, 74, 1], [2, 72, 1.5], [3.5, 67, 0.5]],
    ],
    MEL_B: [
      [[0, 81, 0.5], [0.5, 82, 0.5], [1, 81, 1], [2, 77, 1], [3, 74, 1]],
      [[0, 77, 1], [1, 82, 0.5], [1.5, 81, 0.5], [2, 77, 2]],
      [[0, 81, 1], [1, 77, 0.5], [1.5, 76, 0.5], [2, 72, 1], [3, 77, 1]],
      [[0, 76, 1.5], [1.5, 77, 0.5], [2, 79, 1], [3, 81, 1]],
    ],
    LAYERS: { arp: [[6.8, 18.6], [27, 37]], lead: [[18.6, 24]], drums: [[0, 3.1], [18.6, 24]] },
    INTRO_END: 0, BPM_VIDEO: 118,
  },
});
T.budgetAt = () => null; T.legendAt = () => []; T.shellAt = () => 0;
T.makeProcessAudio = SR => {
  let s = 777, lp = 0;
  const rnd = () => ((s = (s * 1103515245 + 12345) >>> 0) / 4294967296) * 2 - 1;
  return t => {
    const beam = t >= B.fire[0] && t < B.fire[1] ? 1 : 0, sizzle = t >= 20.5 && t < 24 ? (t - 20.5) / 3.5 : 0;
    const n = rnd(); lp += 0.15 * (n - lp);
    return beam * (lp * 0.8 + Math.sin(t * 2 * Math.PI * 95) * 0.25) + sizzle * (n * 0.18 * (rnd() > 0.7 ? 1 : 0.2));
  };
};
export default T;
