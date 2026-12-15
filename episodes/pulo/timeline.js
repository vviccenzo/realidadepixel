// Gamedev episode 1: "E se você soubesse programar a física de um jogo?" — the jump, in Unity. 2D only.
import { makeTimeline, K } from '../../common/core.js';
import { OPS, TAKES, CAPS, CH, DURATION } from './script.js';
import { simulate, LEVELS } from './physics.js';

// sound events derived from the same data that drives the picture
const ev = [];
for (const o of OPS) {
  if (o.op === 'type') { let k = 0; for (let i = 0; i < o.text.length; i++) { if (o.text[i] === ' ' || o.text[i] === '\n') continue; if (k++ % 2 === 0) ev.push({ t: o.t + i / o.cps, type: 'key', what: 'typing' }); } }
  if (o.op === 'replace') { ev.push({ t: o.t, type: 'tick', what: 'select' }); for (let i = 0; i < o.repl.length; i++) ev.push({ t: o.t + 0.45 + i / o.cps, type: 'key', what: 'typing' }); }
  if (o.op === 'file' || o.op === 'inspector') ev.push({ t: o.t, type: 'blip', what: 'new file' });
}
for (const tk of TAKES) {
  if (tk.show === 'ghost') continue;
  let seen = 0, opened = false;
  for (let t = Math.max(tk.on[0], tk.t0); t < tk.on[1]; t += 1 / 30) {
    const s = simulate(tk, t);
    for (const e of s.events.slice(seen)) ev.push({ t, type: e.type === 'jump' ? 'jump' : e.type === 'land' ? 'land' : 'fail', what: tk.id + ' ' + e.type });
    seen = s.events.length;
    const lv = LEVELS[tk.level || 'B'];
    if (tk.chest && lv.chest && !opened && s.grounded && s.x > lv.chest - 1.2) { opened = true; ev.push({ t: t + 0.4, type: 'coin', what: 'chest' }); }
  }
}
for (const c of CH) if (c.n > 1) ev.push({ t: c.t0, type: 'whoosh', what: 'chapter ' + c.name });
for (const c of CAPS) ev.push({ t: c.t0, type: 'blip', what: 'caption' });
ev.push({ t: 3.3, type: 'whoosh', what: 'rewind' });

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
    CHORDS: [[45, [57, 60, 64]], [41, [57, 60, 65]], [48, [55, 60, 64]], [43, [55, 59, 62]]],
    MEL_A: [[[0, 76, 1], [1, 79, 1], [2, 81, 2]], [[0, 77, 2], [2, 76, 2]], [[0, 72, 1], [1, 74, 1], [2, 76, 2]], [[0, 74, 2], [2, 71, 2]]],
    MEL_B: [[[0, 81, 2], [2, 84, 2]], [[0, 81, 2], [2, 77, 2]], [[0, 79, 2], [2, 76, 2]], [[0, 74, 2], [2, 71, 2]]],
    LAYERS: { arp: [[0, DURATION]], lead: [[0, 8], [26.5, 30.5], [146, 160]], drums: [[3.9, 8], [10.5, 55], [70, 90], [105, 160]] }, INTRO_END: 0, BPM_VIDEO: 112,
  },
});
T.budgetAt = () => null; T.legendAt = () => []; T.shellAt = () => 0;
T.makeProcessAudio = () => () => 0;
export default T;
