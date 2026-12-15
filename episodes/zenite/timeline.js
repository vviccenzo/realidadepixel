// Episode B — "A Onda Zênite funcionaria?" All numbers trace back to storyboard.md.
import { makeTimeline, K, smooth, clamp, easeIO } from '../../common/core.js';

export const PLATE_X = 2.4;
export const BEAM_FICTION = [3.5, 7.5];           // fiction: the wave
export const BEAM_REAL = [21.0, 31.0];            // reality: palm laser fed by the flywheel
export const REAL_FROM = 8.3;                     // reality hardware visible from here
export const RPM = 9600, REV = RPM / 60;          // flywheel speed

const T = makeTimeline({
  DURATION: 45,
  STRETCH: 2,                       // 90 s cut: the 45 s story at half pace (music stays 120 BPM)
  REAL_RATE: RPM,                    // counter: flywheel speed in RPM
  MAX_SLOW: 64,
  WATERMARK: '@realidadepixel',
  SPEED_KEYS: [
    { t0: 10.0, t1: 11.0, from: 1, to: 4 },
    { t0: 12.5, t1: 13.0, from: 4, to: 32 },
    { t0: 15.0, t1: 15.5, from: 32, to: 64 },
    { t0: 24.0, t1: 24.5, from: 64, to: 1 },
  ],
  CAMERA: [
    [0, 3.5, K(0.45, 1.15, 0.1, 4.6, 38, 6), K(0.55, 1.2, 0.1, 4.2, 28, 5)],
    [3.5, 8, K(0.95, 1.15, 0.1, 8.4, 22, 6), K(0.95, 1.15, 0.1, 8.0, 8, 6), undefined, 'cut'],
    [8, 10, K(0.05, 1.3, 0.0, 2.4, 55, 6), K(0.04, 1.32, 0.0, 0.85, 68, 8)],
    [10, 15, K(0.04, 1.32, 0.0, 0.85, 68, 8), K(0.04, 1.32, 0.0, 0.7, 40, 12)],
    [15, 19.5, K(0.04, 1.33, 0.0, 0.8, 34, 16), K(0.04, 1.33, 0.0, 0.72, 12, 22)],
    [19.5, 24, K(0.36, 1.35, 0.15, 2.7, -8, 8), K(0.4, 1.35, 0.15, 2.4, 12, 12)],
    [24, 31, K(0.22, 1.15, 0.05, 3.5, 42, 10), K(0.25, 1.15, 0.05, 3.7, 22, 10)],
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
  TITLE: { t0: 0.0, t1: 3.5, lines: [['A ONDA ZÊNITE', false], ['FUNCIONARIA?', true]], sub: 'O NÚCLEO DÁ SÓ 39%', subT: 0.5, cy: 290 },
  LABELS: [
    { t0: 4.5, t1: 7.5, title: 'ONDA ZÊNITE', sub: '3 S, CORTA AÇO', anchor: 'beamMid' },
    { t0: 5.0, t1: 7.5, title: 'NÚCLEO', sub: 'GIRA A 9.600 RPM', anchor: 'coreFront' },
    { t0: 9.5, t1: 14.5, title: 'VOLANTE DE AÇO', sub: '2 KG, RAIO DE 8 CM', anchor: 'rim2' },
    { t0: 11.0, t1: 14.5, title: 'CARCAÇA', sub: 'SEGURA ESTILHAÇOS', anchor: 'housing' },
    { t0: 15.5, t1: 18.5, title: 'ROLAMENTOS', sub: 'ESFERAS DE AÇO', anchor: 'bearingA' },
    { t0: 16.0, t1: 19.5, title: 'GERADOR', sub: 'GIRO VIRA CORRENTE', anchor: 'genN' },
    { t0: 19.5, t1: 23.5, title: 'CABOS', sub: 'LEVAM A CORRENTE', anchor: 'cableArm' },
    { t0: 20.5, t1: 23.5, title: 'LASER', sub: 'CORRENTE VIRA LUZ', anchor: 'emitter' },
    { t0: 25.0, t1: 30.5, title: 'GIROSCÓPIO', sub: 'RESISTE A VIRAR', anchor: 'coreFront' },
  ],
  INFOS: [
    { t0: 5.0, t1: 7.5, lines: ['3 S DE ONDA =', '3.000 J DE LUZ'] },
    { t0: 11.5, t1: 14.5, lines: ['2 KG A 9.600 RPM', 'GUARDAM 3.234 J'] },
    { t0: 24.5, t1: 27.5, lines: ['2.070 J DE CALOR', 'NO PEITO E NA MÃO'] },
    { t0: 27.5, t1: 31.0, lines: ['VIRAR O TRONCO', 'A 3 RAD/S = 19 N·M', 'CONTRA O GIROSCÓPIO'] },
  ],
  FLOWS: [
    { id: 'fic', type: 'light', t0: 3.6, t1: 7.5, rate: 3234, anchors: ['palm', 'beamMid', 'plate'], speed: 3 },
    { id: 'rim', type: 'mech', t0: 9.0, t1: 24.0, rate: 3234, anchors: ['rim0', 'rim1', 'rim2', 'rim3', 'rim4', 'rim5', 'rim6', 'rim7'], loop: true, speed: 0.4 },
    { id: 'shaft', type: 'mech', t0: 15.0, t1: 31.0, rate: 3234, anchors: ['rim3', 'hub', 'genN'], speed: 0.15 },
    { id: 'cable', type: 'elec', t0: 16.5, t1: 31.0, rate: 2911, anchors: ['genN', 'cableOut', 'cableSh', 'cableArm', 'cableWr', 'emitter'], speed: 0.35 },
    { id: 'beamR', type: 'light', t0: 21.0, t1: 31.0, rate: 1164, anchors: ['emitter', 'beamMid', 'plate'], speed: 3 },
  ],
  FLOW_REF: 3234, FLOW_DENSITY: 30,
  NODES: [
    { id: 'gen', t0: 16.0, t1: 31.0, anchor: 'genN', outType: 'elec', rows: [['3.234 J GIRANDO', 'mech'], ['2.911 J ELÉTRICA', 'elec'], ['-323 J CALOR', 'heat']], loss: { type: 'heat', puffs: 2 } },
    { id: 'laser', t0: 21.0, t1: 31.0, anchor: 'emitter', outType: 'light', rows: [['2.911 J ELÉTRICA', 'elec'], ['1.164 J LUZ', 'light'], ['-1.746 J CALOR', 'heat']], loss: { type: 'heat', puffs: 6 } },
  ],
  GAUGES: [{ t0: 10.0, t1: 12.5 }, { t0: 12.5, t1: 15.0 }, { t0: 15.0, t1: 17.5 }, { t0: 24.0, t1: 26.0 }],
  GAP: {
    t0: 31.5, t1: 38.0, title: 'ENERGIA NO VOLANTE', log: false, min: 0, max: 10000, ticks: [0, 2000, 4000, 6000, 8000, 10000], unit: 'J',
    bars: [{ name: 'O NÚCLEO TEM', value: 3234, color: 'green' }, { name: 'A ONDA PEDE', value: 8333, color: 'red' }],
    ratioText: '2,6X', compare: '8.333 J = ERGUER 85 KG A 10 M', compareT: 33.5,
  },
  VERDICT: { t0: 38.5, t1: 45, word: 'QUASE', lines: ['SÓ 1,2 S DOS 3 S', 'A 15.400 RPM DARIA', 'MAS VIRAR = 31 N·M'] },
  EXTRA_EVENTS: [
    { t: 2.5, type: 'charge', dur: 1.0, what: 'charge' }, { t: BEAM_FICTION[0], type: 'zap', what: 'fiction wave' },
    { t: BEAM_REAL[0], type: 'zap', what: 'palm laser' },
  ],
  HUD: { digits: 4, unit: 'RPM DO NÚCLEO', gaugeLog: [2, 4.1], gaugeUnit: 'RPM' },
  MUSIC: {
    // E minor: Em C G D
    CHORDS: [[40, [55, 59, 64]], [48, [55, 60, 64]], [43, [55, 59, 62]], [50, [57, 62, 66]]],
    MEL_A: [
      [[0, 79, 0.5], [0.5, 76, 0.5], [1, 71, 1], [2, 74, 0.5], [2.5, 76, 0.5], [3, 79, 1]],
      [[0, 84, 1.5], [1.5, 83, 0.5], [2, 79, 1], [3, 76, 1]],
      [[0, 74, 0.5], [0.5, 79, 0.5], [1, 83, 1], [2, 86, 1], [3, 83, 1]],
      [[0, 81, 1], [1, 78, 1], [2, 74, 1.5], [3.5, 78, 0.5]],
    ],
    MEL_B: [
      [[0, 83, 1], [1, 86, 0.5], [1.5, 88, 0.5], [2, 86, 1], [3, 83, 1]],
      [[0, 84, 0.5], [0.5, 83, 0.5], [1, 79, 1], [2, 76, 2]],
      [[0, 79, 1], [1, 83, 1], [2, 86, 0.5], [2.5, 88, 0.5], [3, 91, 1]],
      [[0, 90, 1.5], [1.5, 88, 0.5], [2, 86, 1], [3, 81, 1]],
    ],
    LAYERS: { arp: [[8, 15], [24, 45]], lead: [[24, 45]], drums: [[15, 24], [31, 45]] },
    INTRO_END: 8, BPM_VIDEO: 120,
  },
});

// persistent budget: energy stored in the flywheel vs energy the wave needs (requirement grows as losses are revealed)
T.budgetAt = t => {
  if (t < 8) return null;
  let need = 3000;
  if (t >= 16.0) need = 3333;
  if (t >= 21.0) need = 8333;
  return { label: 'ENERGIA', have: 3234, need, unit: 'J' };
};
T.legendAt = t => (t < 8 ? ['light'] : t < 16.5 ? ['mech'] : t < 21 ? ['mech', 'elec', 'heat'] : ['mech', 'elec', 'light', 'heat']);
T.shellAt = t => (t < 8.3 ? 0 : t < 9.0 ? smooth((t - 8.3) / 0.7) : t < 31 ? 1 : t < 31.8 ? 1 - smooth((t - 31) / 0.8) : 0);
// process layer: flywheel whine at 160 Hz that turns into per-revolution clicks in slow motion
T.makeProcessAudio = SR => {
  let ph = 0, xp = 0, yp = 0, last = 1, ring = 0, rp = 0;
  const a = 1 / (1 + 2 * Math.PI * 60 / SR);
  return t => {
    const fv = REV / T.slowAt(t);
    ph += fv / SR;
    const x = (ph % 1) < 0.5 ? 1 : -1;
    if (x !== last) { ring = clamp((25 - fv) / 18, 0, 1); rp = 0; last = x; }
    const y = a * (yp + x - xp); xp = x; yp = y; ring *= 0.996; rp += 1300 / SR;
    return y * 0.5 + ring * Math.sin(2 * Math.PI * rp) * 0.8;
  };
};
export default T;
