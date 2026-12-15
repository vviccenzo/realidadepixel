// Episode "bruxo": e se você pudesse virar um bruxo mutante? 3D scenes with 2D labels, ~72 s.
import { makeTimeline, K } from '../../common/core.js';

export const B = {
  hook: [0, 5.2], ask: [5.2, 8.4], fiction: [8.4, 15.6], virus: [15.6, 23.6], eyeA: [23.6, 28.2], eyeB: [28.2, 32.6],
  muscle: [32.6, 40.6], heart: [40.6, 46.6], reflex: [46.6, 52.6], ladder: [52.6, 58.6], bill: [58.6, 64.6], watt: [64.6, 69.2], loop: [69.2, 72.4],
};
export const DURATION = 72.4;
export const sceneAt = t => Object.entries(B).find(([, [a, b]]) => t >= a && t < b)?.[0] || 'loop';

const ev = [], e = (t, type, what, o = {}) => ev.push({ t, type, what, ...o });
e(0.15, 'blip', 'title'); e(1.0, 'charge', 'eyes', { dur: 0.4 }); e(1.6, 'rise', 'vision'); e(2.2, 'whoosh', 'sword'); e(3.0, 'roar', 'monster');
e(5.2, 'whoosh', 'rewind'); e(5.8, 'blip', 'ask'); e(6.9, 'thunk', 'trip');
e(8.4, 'whoosh', 'lab'); for (let i = 0; i < 3; i++) { e(9.0 + i * 1.1, 'whoosh', 'flask'); e(9.6 + i * 1.1, 'zap', 'pour'); }
for (let i = 0; i < 7; i++) e(12.8 + i * 0.22, 'tick', 'candidate out'); e(14.4, 'stamp', '3 em 10');
e(15.6, 'whoosh', 'micro'); e(16.8, 'thunk', 'disease out'); e(18.2, 'coin', 'gene in'); e(19.6, 'whoosh', 'travel'); e(21.0, 'thunk', 'dock'); e(22.2, 'coin', 'nucleus');
e(23.6, 'whoosh', 'eye'); e(24.4, 'blip', 'sensores'); e(25.6, 'zap', 'espelho'); e(28.2, 'whoosh', 'forest'); e(28.8, 'blip', 'drop'); e(29.8, 'rise', 'sees');
e(32.6, 'whoosh', 'track'); e(33.2, 'thunk', 'brake'); e(35.6, 'crack', 'release'); e(35.8, 'rise', 'grow'); e(37.4, 'blip', 'examples');
e(40.6, 'whoosh', 'heart');
e(46.6, 'whoosh', 'blocks'); e(47.6, 'stamp', 'gun'); e(48.9, 'thunk', 'wall'); e(49.6, 'blip', 'no gene');
e(52.6, 'whoosh', 'stairs'); for (let i = 0; i < 4; i++) e(53.0 + i * 1.35 + 0.35, i === 3 ? 'fail' : 'blip', 'step');
e(58.6, 'whoosh', 'bill'); for (let i = 0; i < 3; i++) e(59.0 + i * 0.6, 'coin', 'price'); for (let k = 0; k < 10; k++) e(61.9 + k * 0.08, 'tick', 'counter'); e(62.8, 'stamp', 'prisao');
e(64.6, 'whoosh', 'watt'); e(65.4, 'charge', 'needle', { dur: 0.8 }); e(66.3, 'stamp', 'impossivel'); e(67.2, 'coin', 'pedacos');
e(69.2, 'whoosh', 'loop'); e(69.8, 'blip', 'flashlight'); e(70.6, 'roar', 'eyes');

const TITLES = [
  { t0: 0.15, t1: 5.1, y: 96, lines: [['E SE VOCÊ VIRASSE', 2, 'white'], ['UM BRUXO', 4, 'gold'], ['MUTANTE?', 4, 'gold']] },
  { t0: 5.6, t1: 8.3, y: 96, lines: [['DÁ PRA MUTAR', 3, 'white'], ['UM HUMANO', 3, 'white'], ['DE VERDADE?', 3, 'gold']] },
  { t0: 8.6, t1: 12.2, y: 96, lines: [['NA FICÇÃO:', 2, 'white'], ['ERVAS + VÍRUS', 3, 'gold'], ['+ POÇÕES', 3, 'gold']] },
  { t0: 12.2, t1: 15.5, y: 96, lines: [['SÓ 3 EM CADA 10', 3, 'gold'], ['AGUENTAM', 3, 'white']] },
  { t0: 15.8, t1: 19.5, y: 96, lines: [['NA VIDA REAL,', 2, 'white'], ['O ATALHO TAMBÉM', 2, 'white'], ['É UM VÍRUS', 3, 'teal']] },
  { t0: 19.5, t1: 23.5, y: 96, lines: [['TIRA A DOENÇA,', 2, 'white'], ['PÕE O GENE', 3, 'gold'], ['E ELE ENTREGA NA CÉLULA', 2, 'white', 20.6]] },
  { t0: 23.8, t1: 28.1, y: 96, lines: [['O GATO ENXERGA', 2, 'white'], ['COM 1/6 DA LUZ', 3, 'gold'], ['MAIS SENSORES + UM ESPELHO', 1, 'cream', 25.6]] },
  { t0: 28.3, t1: 32.5, y: 96, lines: [['2015: COLÍRIO CASEIRO', 2, 'white'], ['ACHOU GENTE', 3, 'gold', 29.8], ['A 50 M NO ESCURO', 2, 'gold', 29.8], ['TEMPORÁRIO · SEM ESTUDO OFICIAL', 1, 'red', 30.6]] },
  { t0: 32.8, t1: 35.7, y: 96, lines: [['MIOSTATINA:', 2, 'white'], ['O FREIO', 3, 'red'], ['DO MÚSCULO', 3, 'red']] },
  { t0: 35.7, t1: 40.5, y: 96, lines: [['SEM FREIO:', 2, 'white'], ['MÚSCULO EM DOBRO', 3, 'gold'], ['CAMUNDONGO, BOI E UM BEBÊ (2004)', 1, 'cream', 37.4]] },
  { t0: 40.8, t1: 46.5, y: 96, lines: [['CORAÇÃO CALMO:', 2, 'white'], ['ESSE NÃO PRECISA', 2, 'teal'], ['DE VÍRUS', 2, 'teal']] },
  { t0: 46.8, t1: 49.5, y: 96, lines: [['REFLEXO:', 2, 'white'], ['NINGUÉM REAGE', 2, 'white'], ['ANTES DE 0,1 S', 3, 'gold']] },
  { t0: 49.5, t1: 52.5, y: 96, lines: [['NENHUM GENE', 3, 'white'], ['CONHECIDO', 3, 'white'], ['ACELERA ISSO', 3, 'red']] },
  { t0: 52.8, t1: 58.5, y: 96, lines: [['DO MAIS PERTO', 2, 'cream'], ['AO MAIS LONGE', 2, 'cream']] },
  { t0: 58.8, t1: 61.8, y: 96, lines: [['CADA MUTAÇÃO = 1', 2, 'white'], ['TERAPIA GÊNICA', 2, 'white'], ['ATÉ 4,25 MILHÕES', 3, 'gold'], ['DE DÓLARES', 2, 'gold']] },
  { t0: 61.8, t1: 64.5, y: 96, lines: [['3 MUTAÇÕES:', 2, 'white'], ['~10 MILHÕES', 3, 'gold'], ['E EDITAR BEBÊ DEU', 2, 'white', 62.8], ['3 ANOS DE PRISÃO', 2, 'red', 62.8]] },
  { t0: 64.8, t1: 69.1, y: 96, lines: [['VEREDITO DO WATT', 2, 'gold']] },
  { t0: 69.6, t1: 72.4, y: 96, lines: [['PELO MENOS', 3, 'white'], ['TEM LANTERNA...', 3, 'gold']] },
];
// framed labels with a leader line to a 3D anchor
const TAGS = [
  { t0: 1.2, t1: 2.7, text: 'OLHOS DE GATO', at: 'eyeR', box: [150, 452] },
  { t0: 9.0, t1: 9.9, text: 'ERVAS', at: 'flask0', box: [190, 200] },
  { t0: 10.1, t1: 11.0, text: 'VÍRUS', at: 'flask1', box: [190, 200] },
  { t0: 11.2, t1: 12.1, text: 'POÇÕES', at: 'flask2', box: [190, 200] },
  { t0: 16.2, t1: 18.0, text: 'PARTE QUE ADOECE', at: 'bad', box: [16, 452] },
  { t0: 18.0, t1: 19.8, text: 'GENE NOVO', at: 'gene', box: [16, 452] },
  { t0: 21.0, t1: 23.5, text: 'NÚCLEO DA CÉLULA', at: 'nuc', box: [16, 452] },
  { t0: 24.4, t1: 27.0, text: 'SENSORES', at: 'rods', box: [16, 452] },
  { t0: 25.6, t1: 28.1, text: 'ESPELHO', at: 'mirror', box: [190, 430] },
  { t0: 30.0, t1: 32.5, text: 'PESSOA A 50 M', at: 'friend', box: [150, 230] },
  { t0: 33.2, t1: 35.7, text: 'MIOSTATINA', at: 'pedal', box: [180, 452] },
  { t0: 35.8, t1: 37.4, text: 'FREIO SOLTO', at: 'pedal', box: [180, 452] },
  { t0: 48.7, t1: 52.5, text: 'LIMITE: 0,1 S', at: 'wall', box: [150, 230] },
  { t0: 53.4, t1: 58.5, text: 'CORAÇÃO: TREINO JÁ DÁ', at: 'step0', box: [16, 456] },
  { t0: 54.75, t1: 58.5, text: 'MÚSCULO: MUTAÇÃO EXISTE', at: 'step1', box: [16, 426] },
  { t0: 56.1, t1: 58.5, text: 'OLHOS: SÓ TESTE CASEIRO', at: 'step2', box: [16, 238] },
  { t0: 57.45, t1: 58.5, text: 'REFLEXO: SEM ATALHO', at: 'step3', box: [16, 206] },
  { t0: 59.0, t1: 61.8, text: '4,25 MI', at: 'flask0', box: [16, 452] },
  { t0: 59.6, t1: 61.8, text: '3,5 MI', at: 'flask1', box: [118, 420] },
  { t0: 60.2, t1: 61.8, text: '3,2 MI', at: 'flask2', box: [216, 452] },
];
const PILLS = [{ t0: 5.2, t1: 5.7, icon: 'rw', text: 'REBOBINA' }, { t0: 15.6, t1: 23.6, icon: 'play', text: 'TERAPIA GÊNICA' },
  { t0: 23.6, t1: 32.6, icon: 'play', text: '1 · OLHOS' }, { t0: 32.6, t1: 40.6, icon: 'play', text: '2 · MÚSCULO' }, { t0: 40.6, t1: 46.6, icon: 'play', text: '3 · CORAÇÃO' }, { t0: 46.6, t1: 52.6, icon: 'play', text: '4 · REFLEXO' }];

const T = makeTimeline({
  STYLE: 'reel', DURATION, STRETCH: 1, REAL_RATE: 1, MAX_SLOW: 64, WATERMARK: { text: '@realidadepixel', x: 12, y: 58 }, SPEED_KEYS: [],
  CAMERA: [[0, DURATION, K(0, 1, 0, 5, 50, 4), K(0, 1, 0, 5, 50, 4)]],
  CHAPTERS: [{ n: 1, t0: 0, t1: DURATION, q: '' }], TITLE: { t0: 0, t1: 0, lines: [] },
  LABELS: [], INFOS: [], FLOWS: [], NODES: [], GAUGES: [],
  VERDICT: { t0: 900, t1: 901, word: '', lines: [] },
  EXTRA_EVENTS: ev,
  TAGS, PILLS, TITLES, BIG: [], END: ['', '', ''],
  HUD: { digits: 5, unit: '', gaugeLog: [2, 4.5], gaugeUnit: 'KW' },
  MUSIC: {
    CHORDS: [[38, [57, 62, 65]], [41, [57, 60, 65]], [43, [55, 59, 62]], [36, [55, 60, 64]]],
    MEL_A: [[[0, 74, 1], [1, 77, 1], [2, 81, 2]], [[0, 79, 2], [2, 77, 2]], [[0, 76, 1], [1, 74, 1], [2, 72, 2]], [[0, 71, 2], [2, 74, 2]]],
    MEL_B: [[[0, 81, 2], [2, 84, 2]], [[0, 82, 2], [2, 79, 2]], [[0, 77, 2], [2, 76, 2]], [[0, 74, 2], [2, 77, 2]]],
    LAYERS: { arp: [[0, DURATION]], lead: [[1.6, 5.2], [15.6, 23.6], [64.6, 69.2]], drums: [[1.6, 5.2], [8.4, 69.2]] }, INTRO_END: 0, BPM_VIDEO: 112,
  },
});
T.budgetAt = () => null; T.legendAt = () => []; T.shellAt = () => 0;
T.farAt = () => 140;
T.makeProcessAudio = SR => { let s = 5, lp = 0; const rnd = () => ((s = (s * 1103515245 + 12345) >>> 0) / 4294967296) * 2 - 1;
  // soft wind in the forest scenes
  return t => { const n = rnd(); lp += 0.02 * (n - lp); const w = t < 8.4 || (t >= 28.2 && t < 32.6) || t >= 69.2 ? 0.9 : 0; return lp * w; }; };
export default T;
