// Episode "mente" v3: e se o ser humano pudesse ler mentes? 2D pixel art, ~90 s.
import { makeTimeline, K } from '../../common/core.js';
import { B, DURATION } from './scenes.js';
import { TITLE_TIMES } from './fx.js';

const ev = [], e = (t, type, what, o = {}) => ev.push({ t, type, what, ...o });
[0, 1, 2, 3, 4].forEach(i => e(0.5 + i * 0.45, 'blip', 'bubble'));
for (let k = 0; k < 12; k++) e(2.6 + k / 6, 'tick', 'more bubbles');
e(4.3, 'zap', 'noise'); e(4.5, 'crack', 'noise 2');
e(6.2, 'whoosh', 'rewind'); e(6.7, 'blip', 'one bubble'); e(7.9, 'rise', 'zoom in');
e(9.2, 'whoosh', 'head'); for (let k = 0; k < 8; k++) e(9.6 + k * 0.6, 'tick', 'neurons'); e(11.6, 'charge', 'field', { dur: 0.6 });
e(15.6, 'whoosh', 'compass'); e(15.8, 'whoosh', 'needle swings'); e(18.6, 'blip', 'nada'); e(19.6, 'whoosh', 'everest'); e(19.8, 'rise', 'mountain'); e(21.6, 'blip', 'paper'); e(22.2, 'stamp', 'folha de papel');
e(25.2, 'whoosh', 'street'); e(26.6, 'thunk', '8 cm'); e(28.0, 'thunk', '12 cm'); e(29.8, 'rise', '1 m'); e(31.8, 'zap', 'car'); e(32.2, 'crack', 'spark'); e(32.4, 'powerdown', 'noise');
e(35.6, 'whoosh', 'lab'); e(36.5, 'blip', 'e de perto');
e(38.0, 'whoosh', 'scan'); e(38.6, 'tick', 'spot'); e(39.4, 'tick', 'spot'); e(40.2, 'tick', 'spot');
e(41.6, 'whoosh', 'train'); for (let k = 0; k < 28; k++) e(41.7 + k * 0.11, 'tick', 'clock'); e(44.7, 'coin', 'pattern');
e(45.4, 'whoosh', 'gist'); e(45.6, 'blip', 'frase'); for (let k = 0; k < 10; k++) e(47.3 + k * 0.2, 'key', 'typing'); e(47.9, 'stamp', 'ideia');
e(50.4, 'whoosh', 'ana'); e(51.1, 'fail', 'garbage');
e(53.4, 'whoosh', 'resist'); e(53.9, 'blip', '7x8'); e(54.4, 'fail', '???');
e(56.6, 'whoosh', 'hospital'); e(57.0, 'rise', 'inset'); e(57.6, 'blip', 'sensores');
e(60.2, 'whoosh', 'inner'); e(60.5, 'blip', 'agua'); for (let i = 0; i < 4; i++) e(61.1 + i * 0.4, 'key', 'word'); e(62.6, 'fail', 'aguia'); e(63.1, 'stamp', '74%');
e(65.2, 'whoosh', 'problem'); for (let k = 0; k < 8; k++) e(65.5 + k * 0.17, 'key', 'leak'); e(66.4, 'fail', 'oops'); e(67.4, 'stamp', 'senha'); e(67.7, 'blip', 'chitty'); e(68.8, 'coin', 'unlock');
e(70.2, 'whoosh', 'ways'); for (let i = 0; i < 3; i++) e(70.5 + i * 1.9, i === 0 ? 'thunk' : i === 1 ? 'blip' : 'coin', 'card');
e(76.8, 'whoosh', 'metro'); e(77.2, 'blip', 'cada'); e(77.7, 'stamp', '16h'); e(79.4, 'blip', '200x16'); for (let k = 0; k < 10; k++) e(80.0 + k * 0.1, 'tick', 'counter'); e(81.4, 'stamp', '133 dias');
e(82.4, 'whoosh', 'watt'); e(83.4, 'tick', 'toc'); e(83.65, 'tick', 'toc'); e(83.9, 'stamp', 'impossivel'); e(84.8, 'coin', 'ja existe');
e(87.0, 'whoosh', 'loop'); e(87.9, 'blip', 'sera que');
for (const t of TITLE_TIMES) e(t, 'blip', 'title');

const T = makeTimeline({
  STYLE: 'reel', DURATION, STRETCH: 1, REAL_RATE: 1, MAX_SLOW: 64, WATERMARK: { text: '@realidadepixel', x: 12, y: 58 }, SPEED_KEYS: [],
  CAMERA: [[0, DURATION, K(0, 1, 0, 5, 50, 4), K(0, 1, 0, 5, 50, 4)]],
  CHAPTERS: [{ n: 1, t0: 0, t1: DURATION, q: '' }], TITLE: { t0: 0, t1: 0, lines: [] },
  LABELS: [], INFOS: [], FLOWS: [], NODES: [], GAUGES: [],
  VERDICT: { t0: 900, t1: 901, word: '', lines: [] },
  EXTRA_EVENTS: ev,
  TAGS: [], PILLS: [], TITLES: [], BIG: [], END: ['', '', ''],
  HUD: { digits: 5, unit: '', gaugeLog: [2, 4.5], gaugeUnit: 'KW' },
  MUSIC: {
    CHORDS: [[40, [55, 59, 64]], [45, [57, 60, 64]], [41, [57, 60, 65]], [43, [55, 59, 62]]],
    MEL_A: [[[0, 76, 1], [1, 79, 1], [2, 83, 2]], [[0, 81, 2], [2, 76, 2]], [[0, 77, 1], [1, 76, 1], [2, 72, 2]], [[0, 74, 2], [2, 71, 2]]],
    MEL_B: [[[0, 83, 2], [2, 86, 2]], [[0, 84, 2], [2, 81, 2]], [[0, 77, 2], [2, 76, 2]], [[0, 74, 2], [2, 79, 2]]],
    LAYERS: { arp: [[0, DURATION]], lead: [[0, 4.3], [38.0, 50.4], [82.4, 87.0]], drums: [[0.5, 4.3], [9.2, 31.8], [35.6, 89.7]] }, INTRO_END: 0, BPM_VIDEO: 116,
  },
});
T.budgetAt = () => null; T.legendAt = () => []; T.shellAt = () => 0;
T.makeProcessAudio = SR => { let s = 3, lp = 0; const rnd = () => ((s = (s * 1103515245 + 12345) >>> 0) / 4294967296) * 2 - 1;
  return t => { const n = rnd(); lp += 0.25 * (n - lp); const hiss = t >= 4.3 && t < 6.2 ? 0.25 : t >= 32.2 && t < 35.6 ? 0.22 * Math.min(1, (t - 32.2) / 1.2) : 0; return n * hiss * 0.5 + lp * hiss; }; };
export default T;
