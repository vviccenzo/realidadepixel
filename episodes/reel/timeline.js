// Episode C, reel cut: "Um relógio que te vira alienígena?" told as one continuous story, no panels.
// Numbers: see ../relogio/storyboard.md (battery ~2,2 Wh = ~7,8 kJ; rebuilding 10,6 kg of protein = 20 a 36 MJ; ~3.000X).
import { makeTimeline, K } from '../../common/core.js';

export const PRESS = 2.2;
export const MORPH = [99, 99.5], UNMORPH = [99.6, 99.9];   // no giant in this cut
export const MICRO_POS = [50, 0, 0];
export const MICRO = [99, 99.5];

// story beats (video time = story time)
export const B = {
  hook: [2.3, 4.6],        // ⏩ what 1 s of the change would do: you boil
  rewind: [4.6, 5.9],      // ◀◀ back, push into the watch
  into: [5.6, 6.4],        // pixel zoom into the skin
  x2d: [6.4, 29.6],        // the cross-section
  signal: [9.4, 12.2],
  focus: [11.6, 17.2],     // zoomed on one cell
  build: [12.6, 16.0],     // DNA, protein, ATP
  stall: [16.0, 17.4],     // no ATP left
  battery: [17.2, 18.6],   // battery drained
  what: [18.6, 24.0],      // ▶ "se tivesse energia": flood, cells change, heat, boil
  freeze: [24.0, 27.0],    // the one number
  back: [27.0, 28.0],      // ◀◀ back to reality
  dead: [28.0, 29.6],      // watch is dead
  out: [29.4, 30.2],       // pixel zoom out
  end: [33.6, 36],         // end card
};

const watch = (d, az, el) => K(0.328, 1.279, -0.206, d, az, el);
const T = makeTimeline({
  STYLE: 'reel',
  DURATION: 36,
  STRETCH: 1,
  REAL_RATE: 20000, MAX_SLOW: 64,
  WATERMARK: '@realidadepixel',
  SPEED_KEYS: [],
  CAMERA: [
    [0, 2.3, K(0.2, 1.2, 0.0, 4.2, 62, 6), K(0.25, 1.25, -0.05, 3.4, 52, 8)],
    [2.3, 4.6, K(0.2, 1.1, 0.0, 4.6, 50, 6), K(0.2, 1.1, 0.0, 4.9, 40, 6)],
    [4.6, 5.95, K(0.25, 1.2, -0.05, 3.2, 26, 10), watch(0.34, -60, 48)],
    [5.95, 30.0, watch(0.34, -60, 48), watch(0.3, -62, 48)],
    [30.0, 30.9, watch(0.5, -60, 40), K(0.25, 1.15, 0.0, 3.8, 58, 6)],
    [30.9, 36, K(0.25, 1.15, 0.0, 3.8, 58, 6), K(0.25, 1.15, 0.0, 4.1, 46, 6)],
  ],
  CHAPTERS: [{ n: 1, t0: 0, t1: 36, q: '' }],
  TITLE: { t0: 0, t1: 0, lines: [] },
  LABELS: [], INFOS: [], FLOWS: [], NODES: [], GAUGES: [],
  VERDICT: { t0: 24.0, t1: 27.0, word: '', lines: [] },   // only drives the snare build into the number
  EXTRA_EVENTS: [
    { t: 1.5, type: 'charge', dur: 0.7, what: 'charge' }, { t: PRESS, type: 'zap', what: 'press' },
    { t: 2.35, type: 'whoosh', what: 'ff' }, { t: 2.9, type: 'rise', what: 'heat' },
    { t: 4.6, type: 'powerdown', what: 'rewind' }, { t: 5.6, type: 'whoosh', what: 'zoom in' },
    { t: 9.5, type: 'zap', what: 'signal' },
    { t: 11.6, type: 'whoosh', what: 'cell' },
    { t: 16.0, type: 'powerdown', what: 'no atp' },
    { t: 17.4, type: 'powerdown', what: 'battery' },
    { t: 18.7, type: 'rise', what: 'flood' }, { t: 20.0, type: 'rise', what: 'heat' },
    ...[21.6, 22.0, 22.3, 22.6, 22.8, 23.0, 23.2, 23.4, 23.55, 23.7, 23.85].map(t => ({ t, type: 'blip', what: 'bubble' })),
    { t: 24.0, type: 'stamp', what: 'freeze' }, { t: 24.7, type: 'thunk', what: 'num2' }, { t: 25.4, type: 'stamp', what: 'falta' },
    { t: 27.0, type: 'powerdown', what: 'rewind' }, { t: 28.1, type: 'zap', what: 'dead' },
    { t: 29.4, type: 'whoosh', what: 'zoom out' }, { t: 33.6, type: 'thunk', what: 'end' },
  ],
  // labels: 1-2 words, thin leader, appear when the thing happens (drawn by fx.js)
  TAGS: [
    { t0: 0.3, t1: 2.1, text: 'VIRA ALIENÍGENA?', at: ['3d', 'watchPt'], side: 'ur' },
    { t0: 3.0, t1: 4.5, text: 'FERVE', at: ['3d', 'chestH'], side: 'ur' },
    { t0: 6.9, t1: 8.5, text: 'RELÓGIO', at: ['2d', 300, 120], side: 'ul' },
    { t0: 8.2, t1: 9.6, text: 'PELE', at: ['2d', 70, 200], side: 'ur' },
    { t0: 9.8, t1: 11.4, text: 'SINAL', at: ['2d', 'spark'], side: 'ur' },
    { t0: 12.6, t1: 13.9, text: 'DNA', at: ['2d', 'dna'], side: 'ul' },
    { t0: 13.9, t1: 15.0, text: 'PROTEÍNA', at: ['2d', 'chain'], side: 'ur' },
    { t0: 15.0, t1: 16.2, text: 'ATP', at: ['2d', 'atp'], side: 'dr' },
    { t0: 16.3, t1: 17.4, text: 'SEM ENERGIA', at: ['2d', 'cell'], side: 'ur' },
    { t0: 17.5, t1: 18.7, text: 'BATERIA: 7,8 KJ', at: ['2d', 'battery'], side: 'dr' },
    { t0: 19.5, t1: 20.9, text: 'MUDANDO', at: ['2d', 'cellB'], side: 'ur' },
    { t0: 20.9, t1: 22.1, text: 'CALOR', at: ['2d', 'cellC'], side: 'ul' },
    { t0: 22.2, t1: 23.9, text: 'FERVE', at: ['2d', 'bubble'], side: 'ur' },
    { t0: 28.2, t1: 29.4, text: 'PIFOU', at: ['2d', 'battery'], side: 'dr' },
    { t0: 31.0, t1: 33.3, text: 'CONTINUA HUMANO', at: ['3d', 'headTop'], side: 'ur' },
  ],
  // top-left time pill, like a VCR: icon + word
  PILLS: [
    { t0: 2.3, t1: 4.6, icon: 'ff', text: '1 SEGUNDO DEPOIS' },
    { t0: 4.6, t1: 6.4, icon: 'rw', text: 'VOLTA' },
    { t0: 6.4, t1: 18.6, icon: 'play', text: 'CÂMERA LENTA' },
    { t0: 18.6, t1: 24.0, icon: 'play', text: 'SE TIVESSE ENERGIA' },
    { t0: 24.0, t1: 27.0, icon: 'pause', text: 'PAUSA' },
    { t0: 27.0, t1: 28.0, icon: 'rw', text: 'REAL' },
    { t0: 28.0, t1: 29.6, icon: 'play', text: 'REAL' },
  ],
  HUD: { digits: 5, unit: '', gaugeLog: [2, 4.5], gaugeUnit: 'KW' },
  MUSIC: {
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
    LAYERS: { arp: [[6.4, 18.6], [27, 36]], lead: [[18.6, 24]], drums: [[18.6, 24]] },
    INTRO_END: 6.4, BPM_VIDEO: 112,
  },
});
T.budgetAt = () => null;
T.legendAt = () => [];
T.shellAt = () => 0;
// process layer: boiling crackle while the tissue heats, ticking of the slow process
T.makeProcessAudio = SR => {
  let s = 12345, lp = 0;
  const rnd = () => ((s = (s * 1103515245 + 12345) >>> 0) / 4294967296) * 2 - 1;
  return t => {
    const boil = t >= 20.5 && t < 24 ? (t - 20.5) / 3.5 : 0;
    const n = rnd(); lp += 0.08 * (n - lp);
    const crack = boil && rnd() > 1 - 0.004 * boil ? rnd() * 3 : 0;
    return lp * 0.9 * boil + crack * 0.25;
  };
};
export default T;
