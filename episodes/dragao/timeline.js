// Episode "dragao" — hook cut v3 (14.4 s): detailed transformation, growth in stages, the square-cube collapse.
import { makeTimeline, K } from '../../common/core.js';
export const MORPH = [99, 99.5], UNMORPH = [99.6, 99.9], MICRO_POS = [50, 0, 0], MICRO = [99, 99.5];
export const B = {
  hook: [0, 1.7], scales: [1.75, 3.1], eyes: [3.35, 3.6], horns: [3.7, 4.4], crest: [5.25, 5.8], tail: [5.2, 6.15], wings: [5.7, 6.5],
  morph: [6.85, 7.2], s1: [7.0, 7.5], s2: [7.8, 8.4], s3: [8.95, 9.75], roar: 9.75, ff: [10.7, 10.95],
  fall: { start: 10.85, touch: 11.3, crack: 11.55, slam0: 11.85, slam1: 12.0, end: 12.5 },
  final: [12.6, 15.45], out: [99, 100],
  // the explanation: Pergunta, Fábrica (massa, ossos, voo), Escada, Conta, Veredito, Loop
  ex: { ask: [12.6, 15.45], massa: [15.45, 21.6], ossos: [21.6, 28.6], voo: [28.6, 34.2], escada: [34.2, 39.8], conta: [39.8, 43.8], veredito: [43.8, 48.4], loop: [48.4, 51.0] },
  // continuous camera: [start, shot, blend-in seconds (0 = cut)]
  shots: [[0, 'full', 0], [1.75, 'hand', 0.9], [3.25, 'face', 0.6], [4.85, 'back', 0.7], [6.8, 'grow', 0.5], [9.8, 'hold', 0.5], [10.85, 'fall1', 0], [11.27, 'fall2', 0], [11.92, 'fall3', 0], [12.6, 'end', 0.7], [15.45, 'massa', 0], [21.6, 'cubes', 0], [26.0, 'bone', 0], [28.6, 'voo', 0], [34.2, 'loop', 0]],
  loop: [99, 100],
  // keys the shared reel fx expects (unused here)
  grow: [90, 91], aim: [90, 91], fire: [90, 91], rewind: [90, 91], into: [90, 91], x2d: [90, 91], what: [90, 91], freeze: [90, 91], back: [90, 91], real: [90, 91], end: [90, 91],
};
const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), sm = u => { u = cl(u); return u * u * (3 - 2 * u); };
// growth in three stages with holds: human size -> 6 m -> 30 m -> 200 m (g = fraction of the 200 m body)
export const G0 = 0.0095;
const STAGES = [[B.s1, G0, 0.03], [B.s2, 0.03, 0.15], [B.s3, 0.15, 1]];
export const growAt = t => { let g = G0; for (const [[a, b], g0, g1] of STAGES) if (t >= a) g = Math.exp(Math.log(g0) + (Math.log(g1) - Math.log(g0)) * sm((t - a) / (b - a))); return g; };
const T = makeTimeline({
  STYLE: 'reel', DURATION: 51.0, STRETCH: 1, REAL_RATE: 1, MAX_SLOW: 64, WATERMARK: { text: '@realidadepixel', x: 12, y: 76 }, SPEED_KEYS: [],
  CAMERA: [[0, 51, K(0, 1, 0, 5, 50, 4), K(0, 1, 0, 5, 50, 4)]],   // the scene drives the camera (continuous move)
  CHAPTERS: [{ n: 1, t0: 0, t1: 51, q: '' }], TITLE: { t0: 0, t1: 0, lines: [] },
  LABELS: [], INFOS: [], FLOWS: [], NODES: [], GAUGES: [],
  VERDICT: { t0: 90, t1: 91, word: '', lines: [] },
  EXTRA_EVENTS: [
    { t: 0.12, type: 'blip', what: 'hook text' }, { t: 1.75, type: 'charge', dur: 0.3, what: 'scales start' },
    ...Array.from({ length: 12 }, (_, i) => ({ t: 1.8 + i * 0.11, type: 'tick', what: 'scale rows' })),
    { t: 3.35, type: 'blip', what: 'eyes' }, { t: 3.7, type: 'rise', what: 'horns' },
    { t: 4.8, type: 'whoosh', what: 'orbit' }, { t: 5.22, type: 'thunk', what: 'tail' }, { t: 5.3, type: 'tick', what: 'spikes' }, { t: 5.45, type: 'tick', what: 'spikes' },
    { t: 5.72, type: 'whoosh', what: 'wings' }, { t: 6.85, type: 'zap', what: 'morph' },
    { t: 7.0, type: 'rise', what: 'stage 1' }, { t: 7.8, type: 'rise', what: 'stage 2' }, { t: 8.95, type: 'rise', what: 'stage 3' },
    { t: 9.75, type: 'roar', what: 'roar' }, { t: 10.7, type: 'whoosh', what: 'ff' },
    { t: 11.3, type: 'thunk', what: 'feet touch' }, { t: 11.55, type: 'crack', what: 'bones crack' }, { t: 12.0, type: 'stamp', what: 'impact' }, { t: 12.05, type: 'crack', what: 'ground cracks' },
    { t: 12.65, type: 'blip', what: 'pergunta' }, { t: 13.6, type: 'blip', what: 'pergunta 2' },
    // 1 massa
    { t: 15.45, type: 'whoosh', what: 'cut massa' }, { t: 15.7, type: 'blip', what: 'tag voce' }, { t: 16.1, type: 'blip', what: 'tag dragao' }, { t: 17.0, type: 'stamp', what: '140.000X' },
    { t: 18.6, type: 'blip', what: 'nada' }, { t: 19.0, type: 'zap', what: 'E=mc2' }, { t: 19.5, type: 'stamp', what: '9x10^23' }, { t: 20.1, type: 'blip', what: '1450 anos' },
    // 2 ossos
    { t: 21.6, type: 'whoosh', what: 'cut cubos' }, { t: 21.8, type: 'tick', what: '1 m' }, { t: 22.2, type: 'blip', what: 'area grid' }, ...Array.from({ length: 10 }, (_, i) => ({ t: 23.0 + i * 0.14, type: 'tick', what: 'layer' })), { t: 23.4, type: 'stamp', what: 'peso x1000' },
    { t: 24.6, type: 'blip', what: 'dragao 100x' }, { t: 25.0, type: 'blip', what: 'osso' }, { t: 25.4, type: 'stamp', what: '100x carga' },
    { t: 26.0, type: 'whoosh', what: 'cut osso' }, { t: 26.45, type: 'thunk', what: 'block lands' }, { t: 26.75, type: 'tick', what: 'creak' }, { t: 27.0, type: 'crack', what: 'bone breaks' }, { t: 27.6, type: 'blip', what: 'nao aguenta' },
    // 3 voo
    { t: 28.6, type: 'whoosh', what: 'cut voo' }, { t: 28.7, type: 'blip', what: 'e voar' }, ...Array.from({ length: 8 }, (_, i) => ({ t: 29.0 + i * 0.9, type: 'whoosh', what: 'flap' })),
    { t: 29.6, type: 'blip', what: 'tag ptero' }, { t: 30.0, type: 'blip', what: 'tag dragao' }, { t: 31.5, type: 'stamp', what: '40.000X' }, { t: 32.3, type: 'blip', what: 'nao decola' }, { t: 33.6, type: 'thunk', what: 'lands' },
    // escada
    { t: 34.2, type: 'whoosh', what: 'card escada' }, ...[0, 1, 2, 3, 4].map(i => ({ t: 34.6 + i * 0.85, type: i === 4 ? 'stamp' : 'blip', what: 'step' })), { t: 38.9, type: 'rise', what: '1450 anos' },
    // conta
    { t: 39.8, type: 'whoosh', what: 'card conta' }, ...Array.from({ length: 12 }, (_, i) => ({ t: 40.6 + i * 0.1, type: 'tick', what: 'counter' })), { t: 41.9, type: 'stamp', what: '5 trilhoes' }, { t: 42.6, type: 'blip', what: 'universo' },
    // veredito
    { t: 43.8, type: 'whoosh', what: 'card watt' }, { t: 44.2, type: 'charge', dur: 1.2, what: 'needle rises' }, { t: 45.4, type: 'zap', what: 'needle pops' }, { t: 45.9, type: 'stamp', what: 'IMPOSSIVEL' },
    ...[0, 1, 2].map(i => ({ t: 46.5 + i * 0.4, type: 'blip', what: 'check' })),
    // loop
    { t: 48.4, type: 'whoosh', what: 'back to start' },
  ],
  // labels: a framed box at a fixed screen spot inside the safe area, a leader line to the part
  TAGS: [
    { t0: 2.0, t1: 3.3, text: 'ESCAMAS', at: ['3d', 'elR'], box: [196, 120] },
    { t0: 3.4, t1: 4.65, text: 'OLHOS DE RÉPTIL', at: ['3d', 'eyeR'], box: [16, 412] },
    { t0: 3.95, t1: 5.0, text: 'CHIFRES', at: ['3d', 'hornR'], box: [200, 104] },
    { t0: 5.4, t1: 6.6, text: 'CAUDA', at: ['3d', 'tailTip'], box: [16, 412] },
    { t0: 5.95, t1: 6.85, text: 'ASAS', at: ['3d', 'wingTip'], box: [220, 120] },
    { t0: 7.3, t1: 8.2, text: '6 M', at: ['3d', 'dhead'], box: [16, 104] },
    { t0: 8.15, t1: 9.0, text: '30 M · 10 ANDARES', at: ['3d', 'dhead'], box: [16, 104] },
    { t0: 9.55, t1: 10.7, text: 'DRAGÃO DE 200 M', at: ['3d', 'dmid'], box: [16, 440] },
    { t0: 15.7, t1: 18.6, text: 'VOCÊ: 70 KG', at: ['3d', 'heroHead'], box: [16, 482] },
    { t0: 16.1, t1: 18.6, text: 'DRAGÃO: 10.000 T', at: ['3d', 'dmid'], box: [120, 140] },
    { t0: 21.8, t1: 23.4, text: '1 M', at: ['3d', 'cube1'], box: [16, 440] },
    { t0: 26.1, t1: 27.0, text: 'OSSO', at: ['3d', 'boneMid'], box: [16, 440] },
    { t0: 26.5, t1: 27.0, text: '100X A CARGA', at: ['3d', 'block'], box: [150, 180] },
    { t0: 29.6, t1: 31.5, text: 'MAIOR VOADOR: 250 KG', at: ['3d', 'ptero'], box: [16, 470] },
    { t0: 30.0, t1: 31.5, text: 'DRAGÃO: 10.000 T', at: ['3d', 'dmid'], box: [120, 140] },
  ],
  PILLS: [{ t0: 10.85, t1: 12.55, icon: 'ff', text: '1 SEGUNDO DEPOIS' }, { t0: 15.45, t1: 21.6, icon: 'play', text: '1 · MASSA' }, { t0: 21.6, t1: 28.6, icon: 'play', text: '2 · OSSOS' }, { t0: 28.6, t1: 34.2, icon: 'play', text: '3 · VOO' }],
  // big centred texts (hook, the crack, the closing line)
  TITLES: [
    { t0: 0.1, t1: 1.75, y: 100, lines: [['E SE VOCÊ', 3, 'white'], ['VIRASSE UM', 3, 'white'], ['DRAGÃO?', 4, 'gold']] },
    { t0: 11.55, t1: 12.35, y: 150, burst: true, lines: [['CRACK!', 6, 'red']] },
    { t0: 12.65, t1: 15.4, y: 110, lines: [['POR QUE', 3, 'white'], ['ELE CAIU?', 3, 'white'], ['E DE ONDE VEIO', 2, 'cream', 13.6], ['TANTA MASSA?', 3, 'gold', 13.6]] },
    { t0: 17.0, t1: 18.6, y: 200, lines: [['140.000X', 5, 'gold'], ['MAIS MASSA', 2, 'white']] },
    { t0: 18.6, t1: 21.6, y: 130, lines: [['MASSA NÃO SURGE DO NADA', 2, 'white'], ['E = MC²', 4, 'gold', 19.0], ['9 X 10²³ J', 3, 'red', 19.5], ['= 1.450 ANOS DE TODA', 2, 'cream', 20.1], ['A ENERGIA DA HUMANIDADE', 2, 'cream', 20.1]] },
    { t0: 22.2, t1: 24.5, y: 130, lines: [['10X MAIOR', 3, 'white'], ['ÁREA X100', 3, 'teal'], ['PESO X1.000', 3, 'gold', 23.4]] },
    { t0: 24.6, t1: 26.0, y: 130, lines: [['O DRAGÃO É 100X:', 2, 'white'], ['PESO X1.000.000', 3, 'red'], ['OSSO X10.000', 3, 'cream', 25.0], ['CADA OSSO: 100X A CARGA', 2, 'gold', 25.4]] },
    { t0: 27.0, t1: 27.6, y: 150, burst: true, lines: [['CRACK!', 6, 'red']] },
    { t0: 27.6, t1: 28.6, y: 140, lines: [['O OSSO', 3, 'white'], ['NÃO AGUENTA', 3, 'white']] },
    { t0: 28.7, t1: 29.9, y: 140, lines: [['E VOAR?', 4, 'white']] },
    { t0: 31.5, t1: 34.2, y: 130, lines: [['40.000X', 5, 'red'], ['MAIS PESADO', 2, 'white'], ['A ASA NÃO SEGURA:', 2, 'cream', 32.3], ['NÃO DECOLA', 3, 'gold', 32.3]] },
  ],
  BIG: [], END: ['', '', ''],
  HUD: { digits: 5, unit: '', gaugeLog: [2, 4.5], gaugeUnit: 'KW' },
  MUSIC: {
    CHORDS: [[38, [57, 62, 65]], [46, [58, 62, 65]], [41, [57, 60, 65]], [48, [55, 60, 64]]],
    MEL_A: [[[0, 74, 1], [1, 77, 1], [2, 81, 2]], [[0, 79, 2], [2, 77, 2]], [[0, 74, 1], [1, 72, 1], [2, 69, 2]], [[0, 70, 2], [2, 72, 2]]],
    MEL_B: [[[0, 81, 2], [2, 84, 2]], [[0, 82, 2], [2, 81, 2]], [[0, 77, 2], [2, 74, 2]], [[0, 76, 2], [2, 77, 2]]],
    LAYERS: { arp: [[0, 51]], lead: [[7.0, 10.7], [34.2, 39.8], [43.8, 48.4]], drums: [[1.75, 10.7], [12.0, 51]] }, INTRO_END: 0, BPM_VIDEO: 110,
  },
});
T.budgetAt = () => null; T.legendAt = () => []; T.shellAt = () => 0;
T.farAt = (t, k) => Math.max(700, k.d * 4 + 400);
T.makeProcessAudio = SR => { let s = 7, lp = 0; const rnd = () => ((s = (s * 1103515245 + 12345) >>> 0) / 4294967296) * 2 - 1;
  return t => { const n = rnd(); lp += 0.03 * (n - lp); const st = [[7.0, 7.6], [7.8, 8.5], [8.95, 9.85]].some(([a, b]) => t >= a && t < b), rum = st ? 1.1 : t >= 12.0 && t < 13.2 ? 2 * Math.max(0, 1 - (t - 12.0) / 1.2) : t >= 1.75 && t < 3.1 ? 0.3 : 0; return lp * rum; }; };
export default T;
