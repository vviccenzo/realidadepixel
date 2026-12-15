import { THREE, ramp } from '../../common/materials.js';
import { BaseScene } from '../../common/scenebase.js';
import { buildCharacter, applyPose } from '../../common/character.js';
import { HERO2, buildQuarry } from './models.js';
import { B } from './timeline.js';

const lerp = (a, b, u) => a + (b - a) * u;
const mixPose = (a, b, u) => { const o = {}; for (const k of new Set([...Object.keys(a), ...Object.keys(b)])) { const x = a[k] ?? b[k], y = b[k] ?? a[k]; o[k] = Array.isArray(x) ? x.map((v, i) => lerp(v, y[i], u)) : lerp(x, y, u); } return o; };
// ---------- poses (original: open palm forward, the other hand bracing the forearm) ----------
export const IDLE = { shR: [-0.12, 0, 0.05], elR: 0.15, shL: [0.12, 0, 0.05], elL: 0.15, curlR: 0.35, curlL: 0.35 };
export const STANCE = { hipsY: -0.05, lean: 0.04, shR: [-0.2, 0, 0.3], elR: 0.9, curlR: 1.2, shL: [0.2, 0, 0.3], elL: 0.9, curlL: 1.2, thR: 0.3, knR: 0.3, thL: -0.25, knL: 0.15, head: [0, 0, 0.02] };
export const PALMS = { hipsY: -0.08, lean: 0.1, shR: [-0.28, 0, 1.45], elR: 0.12, wrR: [0, 0, 1.2], curlR: 0.0, thumbR: 0.0, shL: [0.28, 0, 1.45], elL: 0.12, wrL: [0, 0, 1.2], curlL: 0.0, thumbL: 0.0, thR: 0.35, knR: 0.35, thL: -0.3, knL: 0.2, head: [0, 0, 0.04] };
export const HANDS_HURT = { hipsY: -0.42, lean: 0.4, head: [0, 0, -0.5], shR: [-0.12, 0, 0.5], elR: 1.35, wrR: [1.2, 0, 0], curlR: 0.35, shL: [0.12, 0, 0.5], elL: 1.35, wrL: [-1.2, 0, 0], curlL: 0.35, thR: 1.5, knR: 1.75, thL: 0.15, knL: 1.9 };
export const AIM = { hipsY: -0.07, lean: 0.12, twist: 0.1, shR: [-0.05, 0, 1.55], elR: 0.05, wrR: [0, 0, 1.25], curlR: 0.05, thumbR: 0.0, shL: [-0.8, 0, 1.15], elL: 1.15, wrL: [0, 0, 0.2], curlL: 1.0, thR: 0.35, knR: 0.35, thL: -0.3, knL: 0.2, head: [0, -0.05, 0.05] };
export const RECOIL = { ...AIM, lean: -0.02, hipsY: -0.1, shR: [-0.05, 0, 1.75], elR: 0.25 };
export const KNEEL = { hipsY: -0.42, lean: 0.35, head: [0, 0, -0.15], shR: [-0.1, 0, 0.25], elR: 0.3, curlR: 0.6, shL: [0.1, 0, 0.25], elL: 0.3, curlL: 0.6, thR: 1.5, knR: 1.75, thL: 0.15, knL: 1.9 };
export const LOOKHAND = { shR: [-0.15, 0, 1.0], elR: 1.5, wrR: [0, 0, -0.6], curlR: 0.15, head: [0, 0.1, -0.25], shL: [0.12, 0, 0.1], elL: 0.3 };
export const SHRUG = { head: [0.15, 0, -0.06], shR: [-0.3, 0, 0.25], elR: 1.5, curlR: 0.05, wrR: [1.3, 0, 0], shL: [0.3, 0, 0.25], elL: 1.5, curlL: 0.05, wrL: [-1.3, 0, 0], thL: 0.06, knL: 0.1 };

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
function alive(p, pt, amt, t) {
  const o = JSON.parse(JSON.stringify(p)), A = (k, i, v) => { o[k] = o[k] ?? [0, 0, 0]; o[k][i] += v; };
  o.breathe = 0.012 * S(pt * TAU / 3.6);
  if (amt) {
    const w = S(pt * TAU / 5.3);
    o.sway = (o.sway || 0) + 0.012 * w * amt; o.hipsY = (o.hipsY || 0) - 0.004 * Math.abs(w);
    o.twist = (o.twist || 0) + 0.04 * amt * S(pt * TAU / 7.1 + 1);
    A('head', 1, amt * (0.08 * S(pt * TAU / 6.3) + 0.03 * S(pt * TAU / 2.9))); A('head', 2, 0.025 * amt * S(pt * TAU / 3.6 + 0.6));
    for (const k of ['R', 'L']) { A('sh' + k, 2, 0.03 * amt * S(pt * TAU / 3.6 + (k === 'R' ? 0.4 : 1.1))); o['el' + k] = (o['el' + k] ?? 0.12) + 0.04 * amt * S(pt * TAU / 3.6 + 0.9); }
  }
  const env = (a, b, r = 0.2) => Math.max(0, Math.min(1, (t - a) / r, (b - t) / r));
  // charging: the arm trembles; firing: recoil shake
  { const e = env(1.7, 2.1, 0.15); if (e) { A('shR', 2, 0.03 * e * S(pt * TAU * 11)); A('shL', 2, 0.03 * e * S(pt * TAU * 13)); } }
  { const e = env(2.0, 3.1, 0.1); if (e) { A('shR', 2, 0.04 * e * S(pt * TAU * 17)); A('shL', 2, 0.04 * e * S(pt * TAU * 15)); o.lean -= 0.04 * e; } }
  { const e = env(3.2, 4.9, 0.2); if (e) { A('wrR', 0, 0.5 * e * S(pt * TAU * 5)); A('wrL', 0, 0.5 * e * S(pt * TAU * 5 + 1)); } }
  // overheated: panting
  { const e = env(3.1, 5.0, 0.3); if (e) { o.breathe += 0.035 * e * S(pt * TAU / 0.8); A('head', 2, 0.05 * e * S(pt * TAU / 0.8)); } }
  // after: shakes the hand, then shakes the head
  { const e = env(31.4, 32.3, 0.2); if (e) { A('wrR', 0, 0.4 * e * S(pt * TAU * 3)); } }
  { const e = env(32.8, 33.9, 0.25); if (e) A('head', 1, 0.3 * e * S((t - 32.8) * TAU * 1.6)); }
  return o;
}
const BASE = { hipsY: 0, lean: 0, twist: 0, sway: 0, head: [0, 0, 0], shR: [-0.12, 0, 0], shL: [0.12, 0, 0], elR: 0.12, elL: 0.12, wrR: [0, 0, 0], wrL: [0, 0, 0], curlR: 0.15, curlL: 0.15, thumbR: 0.2, thumbL: 0.2, thR: 0, knR: 0, thL: 0, knL: 0 };
const full = tr => tr.map(([a, P, d]) => [a, { ...BASE, ...P }, d]);
const TRACK = full([
  [0, IDLE], [0.5, IDLE], [1.1, STANCE, 0.5], [1.25, STANCE], [1.9, PALMS, 0.55], [3.0, PALMS],
  [3.1, HANDS_HURT, 0.05], [5.0, HANDS_HURT], [5.9, PALMS, 0.8], [30.2, PALMS],
  [30.9, PALMS], [31.4, LOOKHAND, 0.45], [32.2, LOOKHAND], [32.8, SHRUG, 0.5], [33.9, SHRUG], [34.0, IDLE, 0.1], [40, IDLE],
]);

export class Mechanism extends BaseScene {
  constructor(canvas, T) {
    super(canvas, T);
    const s = this.scene;
    const ch = buildCharacter(HERO2); this.ch = ch; s.add(ch.root);
    s.add(buildQuarry());
    this.anchor('palmR', ch.J.handR, [0.0, -0.06, 0]); this.anchor('palmL', ch.J.handL, [0.0, -0.06, 0]); this.anchor('chestH', ch.J.spine, [0.09, 0.32, 0]);
    this.anchor('headTop', ch.J.head, [0.0, 0.25, 0]); this.anchor('armR', ch.J.shR, [0.0, -0.15, 0]);
    this.sheets = { p_PALMS: () => { const c = buildCharacter(HERO2); applyPose(c.J, PALMS); return c.root; }, p_HURT: () => { const c = buildCharacter(HERO2); applyPose(c.J, HANDS_HURT); return c.root; } };
  }
  update(t) {
    const pt = this.T.procTime(t);
    const still = t >= 5.6 && t < 30.2 ? 0 : t >= 1.2 && t < 3.1 ? 0.3 : 1;
    applyPose(this.ch.J, alive(sample(TRACK, t, 1.0), pt, still, t));
    return {};
  }
}
