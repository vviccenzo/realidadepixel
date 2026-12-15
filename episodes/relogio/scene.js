import { THREE, ramp, setGhost } from '../../common/materials.js';
import { BaseScene } from '../../common/scenebase.js';
import { buildCharacter, applyPose } from '../../common/character.js';
import { mesh, extrude, roundRect } from '../../common/geom.js';
import { smooth, easeOutBack } from '../../common/core.js';
import { PERSON, GIANT, buildWatch, buildCell } from './models.js';
import { PRESS, MORPH, UNMORPH, MICRO_POS } from './timeline.js';

const lerp = (a, b, u) => a + (b - a) * u;
const mixPose = (a, b, u) => { const o = {}; for (const k of new Set([...Object.keys(a), ...Object.keys(b)])) { const x = a[k] ?? b[k], y = b[k] ?? a[k]; o[k] = Array.isArray(x) ? x.map((v, i) => lerp(v, y[i], u)) : lerp(x, y, u); } return o; };
const IDLE = { shR: [-0.12, 0, 0.05], elR: 0.15, shL: [0.12, 0, 0.05], elL: 0.15, curlR: 0.25, curlL: 0.25, wrR: [0, 0, 0], wrL: [0, 0, 0] };
export const CHECK = { shL: [0.2, 0, 0.45], elL: 1.7, wrL: [0, 0, 0], curlL: 0.6, shR: [-0.2, 0, 0.62], elR: 1.55, curlR: 0.9, head: [0, 0, -0.32], lean: 0.04 };
const POWER = { hipsY: -0.06, shR: [-0.9, 0, 0.3], elR: 0.6, curlR: 1.3, shL: [0.9, 0, 0.3], elL: 0.6, curlL: 1.3, thR: 0.25, knR: 0.25, thL: -0.2, knL: 0.2, lean: -0.06, head: [0, 0, 0.1] };
export const FAN = { hipsY: -0.02, lean: 0.06, head: [0, 0, 0.18], shR: [-0.35, 0, 1.25], elR: 2.0, curlR: 0.05, thumbR: 0.05, wrR: [0, 0, 0.3], shL: [0.15, 0, 0.1], elL: 0.3, curlL: 0.5 };
export const WIPE = { lean: 0.1, head: [0, 0, -0.12], shR: [-0.25, 0, 2.15], elR: 2.35, curlR: 0.2, wrR: [0, 0, 0.2], shL: [0.15, 0, 0.15], elL: 0.35, curlL: 0.5 };
export const HOT2 = { hipsY: -0.09, lean: 0.42, head: [0, 0, -0.05], shR: [-0.1, 0, 0.3], elR: 0.2, shL: [0.1, 0, 0.3], elL: 0.2, curlR: 0.4, curlL: 0.4, thR: 0.45, knR: 0.55, thL: 0.45, knL: 0.55 };
export const THINK = { head: [0.06, 0.25, 0.08], shR: [-0.05, 0, 0.95], elR: 2.45, curlR: 0.9, wrR: [0, 0, -0.3], shL: [-0.15, 0, 0.5], elL: 1.55, curlL: 0.6, thR: 0.05, knR: 0.08 };
export const SURPRISE = { hipsY: 0.0, lean: -0.08, head: [0, 0, 0.22], shR: [-0.95, 0, 0.35], elR: 0.55, curlR: 0.0, thumbR: 0.0, shL: [0.95, 0, 0.35], elL: 0.55, curlL: 0.0, thumbL: 0.0 };
export const SHRUG = { head: [0.15, 0, -0.06], shR: [-0.3, 0, 0.25], elR: 1.5, curlR: 0.05, wrR: [1.3, 0, 0], shL: [0.3, 0, 0.25], elL: 1.5, curlL: 0.05, wrL: [-1.3, 0, 0], thL: 0.06, knL: 0.1 };
export const G_HANDS = { head: [0, 0, -0.42], lean: 0.05, shR: [-0.35, 0, 0.95], elR: 1.1, curlR: 0.15, wrR: [0.9, 0, 0], shL: [0.35, 0, 0.95], elL: 1.1, curlL: 0.15, wrL: [-0.9, 0, 0] };
export const G_GUARD = { hipsY: -0.08, lean: 0.1, head: [0, 0, 0.0], shR: [-0.45, 0, 1.1], elR: 2.1, curlR: 1.4, shL: [0.45, 0, 1.25], elL: 2.0, curlL: 1.4, thR: 0.35, knR: 0.35, thL: -0.25, knL: 0.25 };
const HOT = { hipsY: -0.04, lean: 0.18, head: [0, 0, -0.3], shR: [-0.25, 0, 0.1], elR: 0.4, shL: [0.25, 0, 0.1], elL: 0.4, curlR: 0.8, curlL: 0.8, thR: 0.1, knR: 0.15, thL: 0.1, knL: 0.15 };

// ---------- acting engine ----------
// keys: [storyTime, pose, gesture?]. Between keys an ease with a small overshoot; joints lag behind the core (follow-through).
const easeIO = u => { u = Math.min(1, Math.max(0, u)); const s = 0.9, v = u * 2; return v < 1 ? 0.5 * v * v * ((s + 1) * v - s) : 0.5 * ((v - 2) * (v - 2) * ((s + 1) * (v - 2) + s) + 2); };
const GROUP = k => /^(hips|lean|twist|sway|breathe)/.test(k) ? 0 : k === 'head' ? -0.05 : /^sh/.test(k) ? 0.04 : /^el/.test(k) ? 0.09 : /^(wr|curl|thumb)/.test(k) ? 0.15 : 0.02;
const poseAt = (track, t) => {
  let i = 0; while (i < track.length - 1 && track[i + 1][0] <= t) i++;
  const [t0, A, dur0] = track[i]; if (i === track.length - 1 || t < t0) return track[Math.min(i, track.length - 1)][1];
  const [t1, B, dur] = track[i + 1], d = dur ?? Math.min(0.8, t1 - t0);   // move during the last `d` seconds before the next key
  return mixPose(A, B, easeIO((t - (t1 - d)) / d));
};
function sample(track, t, k) {
  const keys = new Set(track.flatMap(e => Object.keys(e[1]))), out = {};
  const cache = new Map();
  for (const key of keys) {
    const tt = t - GROUP(key) * k, c = cache.get(tt) ?? poseAt(track, tt); cache.set(tt, c);
    if (c[key] !== undefined) out[key] = c[key];
  }
  return out;
}
const TAU = Math.PI * 2, S = Math.sin;
// living layer: breathing, weight shift, glances, plus gestures (tap, fan, head shake) keyed on story time
function alive(p, pt, amt, t, big = 1) {
  const o = JSON.parse(JSON.stringify(p)), A = (k, i, v) => { o[k] = o[k] ?? [0, 0, 0]; o[k][i] += v; };
  o.breathe = 0.012 * S(pt * TAU / 3.6);
  if (amt) {
    const w = S(pt * TAU / 5.3);
    o.sway = (o.sway || 0) + 0.014 * w * big; o.hipsY = (o.hipsY || 0) - 0.004 * Math.abs(w);
    o.knR = (o.knR || 0) + 0.05 * Math.max(0, w); o.knL = (o.knL || 0) + 0.05 * Math.max(0, -w);
    o.twist = (o.twist || 0) + 0.05 * S(pt * TAU / 7.1 + 1);
    o.lean = (o.lean || 0) + 0.012 * S(pt * TAU / 3.6);
    A('head', 1, 0.1 * S(pt * TAU / 6.3) + 0.04 * S(pt * TAU / 2.9)); A('head', 0, 0.03 * S(pt * TAU / 4.7)); A('head', 2, 0.03 * S(pt * TAU / 3.6 + 0.6));
    for (const [k, sg] of [['R', 1], ['L', -1]]) { A('sh' + k, 2, 0.04 * S(pt * TAU / 3.6 + (sg > 0 ? 0.4 : 1.1))); o['el' + k] = (o['el' + k] ?? 0.12) + 0.05 * S(pt * TAU / 3.6 + 0.9); }
  }
  const env = (a, b, r = 0.25) => Math.max(0, Math.min(1, (t - a) / r, (b - t) / r));
  // index tap on the watch right before the press
  { const e = env(1.95, 2.5, 0.1); if (e) { o.elR = (o.elR ?? 0) - 0.12 * e * Math.max(0, S((t - 1.95) * TAU * 3.6)); } }
  // fanning the face with the right hand
  { const e = env(26.9, 29.4); if (e) { A('wrR', 0, 0.55 * e * S(pt * TAU * 2.6)); o.elR += 0.12 * e * S(pt * TAU * 2.6 + 0.8); } }
  // wiping the forehead: the hand slides across
  { const e = env(25.4, 26.5); if (e) { A('shR', 1, 0.35 * e * S((t - 25.4) * TAU / 1.1)); } }
  // panting in the heat
  { const e = env(24.6, 31.2, 0.5); if (e) { o.breathe += 0.02 * e * S(pt * TAU / 0.9); A('head', 2, 0.04 * e * S(pt * TAU / 0.9)); } }
  // head shake "no" after the stamp
  { const e = env(39.6, 41.4, 0.3); if (e) A('head', 1, 0.32 * e * S((t - 39.6) * TAU * 1.6)); }
  // giant: roar shudder
  { const e = env(6.5, 7.3, 0.15) * (big > 1 ? 1 : 0); if (e) { A('head', 2, 0.05 * e * S(pt * TAU * 9)); o.lean -= 0.04 * e; } }
  return o;
}
// story-time acting (see storyboard): hold keys repeat the same pose
const BASE = { hipsY: 0, lean: 0, twist: 0, sway: 0, head: [0, 0, 0], shR: [-0.12, 0, 0], shL: [0.12, 0, 0], elR: 0.12, elL: 0.12, wrR: [0, 0, 0], wrL: [0, 0, 0], curlR: 0.15, curlL: 0.15, thumbR: 0.2, thumbL: 0.2, thR: 0, knR: 0, thL: 0, knL: 0 };
const full = tr => tr.map(([a, P, d]) => [a, { ...BASE, ...P }, d]);
const PERSON_TRACK = full([
  [0, IDLE], [1.2, IDLE], [2.0, CHECK, 0.7], [2.5, CHECK],
  [7.4, HOT2], [7.85, CHECK, 0.45], [16.3, CHECK],
  [24.0, CHECK], [24.9, HOT, 0.8], [25.4, HOT], [25.9, WIPE, 0.5], [26.4, WIPE], [26.9, FAN, 0.5], [29.3, FAN], [29.9, HOT2, 0.6], [30.8, HOT2],
  [31.8, IDLE, 0.9], [32.4, IDLE], [33.2, THINK, 0.8], [35.3, THINK], [35.8, SURPRISE, 0.4], [36.9, SURPRISE], [37.6, IDLE, 0.7],
  [38.4, IDLE], [39.1, CHECK, 0.6], [39.6, CHECK], [41.6, CHECK], [42.3, SHRUG, 0.6], [43.6, SHRUG], [44.4, IDLE, 0.8], [45, IDLE],
]);
const GIANT_TRACK = full([
  [0, POWER], [2.6, POWER], [4.0, G_HANDS, 0.9], [5.0, G_HANDS], [5.7, G_GUARD, 0.6], [6.3, G_GUARD], [6.7, POWER, 0.35], [8.5, POWER],
]);

export class Mechanism extends BaseScene {
  constructor(canvas, T) {
    super(canvas, T);
    const s = this.scene;
    const ch = buildCharacter(PERSON); this.ch = ch; s.add(ch.root);
    const w = buildWatch(); w.scale.setScalar(1.15); w.position.set(0.03, -0.232, 0); w.rotation.z = -Math.PI / 2; ch.J.elL.add(w); this.watch = w;   // on the back of the left wrist
    const gi = buildCharacter(GIANT); gi.root.scale.setScalar(1.7); s.add(gi.root); this.gi = gi;
    const cell = buildCell(); cell.position.set(...MICRO_POS); s.add(cell); this.cell = cell;
    s.add(mesh(extrude(roundRect(3.0, 1.8, 0.1), 0.02, 0.004).rotateX(Math.PI / 2), ramp('ink', { ghost: 0.35, noRim: true, noOutline: true }), 0.2, -0.012, 0.0));
    for (const z of [0.092, -0.092]) s.add(mesh(new THREE.CircleGeometry(0.13, 16).rotateX(-Math.PI / 2), ramp('ink', { ghost: 0.5, noRim: true, noOutline: true }), 0.07, 0.002, z));
    for (const src of [w.userData.anchors, cell.userData.anchors]) Object.assign(this.anchors, src);
    this.anchor('foreL', ch.J.elL, [0.0, -0.12, 0]); this.anchor('upperL', ch.J.shL, [0.0, -0.15, 0]); this.anchor('chestH', ch.J.spine, [0.09, 0.32, 0]);
    this.anchor('hipsH', ch.J.hips, [0.1, -0.05, 0]); this.anchor('giantChest', gi.J.spine, [0.12, 0.3, 0.05]); this.anchor('watchPt', w, [0, 0.01, 0]); this.anchor('headTop', ch.J.head, [0.0, 0.25, 0]);
    this.sheets = {
      relogio: () => buildWatch(),
      ...Object.fromEntries(Object.entries({ FAN, WIPE, HOT2, THINK, SURPRISE, SHRUG }).map(([k, P]) => ['p_' + k, () => { const c = buildCharacter(PERSON); applyPose(c.J, P); return c.root; }])),
      ...Object.fromEntries(Object.entries({ G_HANDS, G_GUARD }).map(([k, P]) => ['p_' + k, () => { const c = buildCharacter(GIANT); applyPose(c.J, P); return c.root; }])),
      celula: () => buildCell(),
      gigante: () => { const c = buildCharacter(GIANT); applyPose(c.J, POWER); return c.root; },
      pessoa: () => { const c = buildCharacter(PERSON); applyPose(c.J, CHECK); const ww = buildWatch(); ww.scale.setScalar(1.15); ww.position.set(0.03, -0.232, 0); ww.rotation.z = -Math.PI / 2; c.J.elL.add(ww); return c.root; },
    };
  }
  update(t) {
    const pt = this.T.procTime(t);
    // ---- person: keyframed acting + follow-through + a living idle layer ----
    const P = sample(PERSON_TRACK, t, 1.0);
    const still = t >= 7.9 && t < 16.3 ? 0 : 1;          // the watch close-ups need a rock-steady left arm
    applyPose(this.ch.J, alive(P, pt, still, t));
    // ---- giant: arrival, looks at its hands, guard, roar ----
    applyPose(this.gi.J, alive(sample(GIANT_TRACK, t, 1.0), pt * 0.8, 1, t, 1.4));
    // morph: the person dithers out while the giant grows in (and back)
    let g = 0;
    if (t >= MORPH[0] && t < MORPH[1]) g = smooth((t - MORPH[0]) / (MORPH[1] - MORPH[0]));
    else if (t >= MORPH[1] && t < UNMORPH[0]) g = 1;
    else if (t >= UNMORPH[0] && t < UNMORPH[1]) g = 1 - smooth((t - UNMORPH[0]) / (UNMORPH[1] - UNMORPH[0]));
    setGhost(this.ch.root, 1 - g); this.ch.root.visible = g < 0.99;
    setGhost(this.gi.root, g); this.gi.root.visible = g > 0.01;
    const sc = 1.7 * (0.6 + 0.4 * (t >= MORPH[0] && t < MORPH[1] + 0.4 ? easeOutBack((t - MORPH[0]) / (MORPH[1] - MORPH[0] + 0.4)) : 1));
    this.gi.root.scale.setScalar(sc);
    this.watch.userData.rot.hands.rotation.y = -pt * 0.5;
    this.watch.userData.rot.face.visible = !(t >= 9.0 && t < 15.0);
    this.cell.userData.rot.dna.rotation.y = pt * 0.6;
    return { morph: g };
  }
}
