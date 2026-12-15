// Character animation layer for "bruxo": keyframed clips with per-key easing, successive breaking of joints
// (chain delays), damped springs (follow-through), an "alive" idle layer (breathing, weight shift, gaze), look-at,
// walk/run cycles (contact / down / passing / up) and anatomical joint limits.

const cl = (v, a, b) => Math.max(a, Math.min(b, v)), lerp = (a, b, u) => a + (b - a) * u, TAU = Math.PI * 2;
export const EASE = {
  lin: u => u,
  io: u => u * u * (3 - 2 * u),                                   // slow in / slow out
  out: u => 1 - (1 - u) ** 3,                                      // fast start, soft landing
  in: u => u * u * u,                                              // slow start, hard stop
  back: u => { const s = 1.9; u -= 1; return u * u * ((s + 1) * u + s) + 1; },   // passes the mark and comes back
  snap: u => 1 - (1 - u) ** 5,
};
export const BASE = { hipsY: 0, sway: 0, lean: 0, lean2: 0, twist: 0, roll: 0, head: [0, 0, 0], shR: [-0.12, 0, 0], shL: [0.12, 0, 0], elR: 0.15, elL: 0.15,
  wrR: [0, 0, 0], wrL: [0, 0, 0], curlR: 0.35, curlL: 0.35, thumbR: 0.2, thumbL: 0.2, thR: 0, knR: 0, thL: 0, knL: 0, breathe: 0 };
export const P = o => ({ ...structuredClone(BASE), ...structuredClone(o) });

// which group each channel belongs to: drives the chain delay and the spring
const GROUP = { hipsY: 'core', sway: 'core', lean: 'core', lean2: 'core', twist: 'chest', roll: 'core', thR: 'leg', knR: 'leg', thL: 'leg', knL: 'leg',
  head: 'head', shR: 'sh', shL: 'sh', elR: 'el', elL: 'el', wrR: 'wr', wrL: 'wr', curlR: 'wr', curlL: 'wr', thumbR: 'wr', thumbL: 'wr', breathe: 'core' };
const DELAY = { core: 0, leg: 0, chest: 0.03, sh: 0.05, head: 0.07, el: 0.09, wr: 0.13 };            // seconds (1–4 frames)
const SPRING = { core: [30, 0.95], leg: [42, 1.0], chest: [24, 0.8], sh: [22, 0.62], head: [17, 0.55], el: [20, 0.55], wr: [16, 0.45] };   // omega, zeta

// anatomical limits (radians) in this rig's axes
const LIM = { thR: [-0.55, 2.2], thL: [-0.55, 2.2], knR: [0, 2.6], knL: [0, 2.6], elR: [0, 2.55], elL: [0, 2.55], lean: [-1.3, 0.7],
  shR: [[-3.0, 0.35], [-1.2, 1.2], [-0.9, 3.05]], shL: [[-0.35, 3.0], [-1.2, 1.2], [-0.9, 3.05]], head: [[-0.5, 0.5], [-1.2, 1.2], [-0.6, 0.85]] };
export function clampPose(p) {
  for (const [k, L] of Object.entries(LIM)) { if (Array.isArray(p[k])) p[k] = p[k].map((v, i) => cl(v, L[i][0], L[i][1])); else p[k] = cl(p[k], L[0], L[1]); }
  return p;
}
function mix(a, b, u) { const o = {}; for (const k in BASE) { const x = a[k] ?? BASE[k], y = b[k] ?? BASE[k]; o[k] = Array.isArray(x) ? x.map((v, i) => lerp(v, y[i], u)) : lerp(x, y, u); } return o; }
export { mix as mixPose };

// a clip: [{t, p, e}] sorted by t; each channel reads the clip at (u - its delay)
export function sampleClip(keys, u) {
  const out = {};
  for (const k in BASE) {
    const uu = u - DELAY[GROUP[k]];
    let i = 0; while (i < keys.length - 1 && keys[i + 1].t <= uu) i++;
    const A = keys[i], Bk = keys[Math.min(i + 1, keys.length - 1)];
    let v;
    if (uu <= A.t || A === Bk) v = A.p[k] ?? BASE[k];
    else { const f = (EASE[Bk.e || 'io'])((uu - A.t) / (Bk.t - A.t)), x = A.p[k] ?? BASE[k], y = Bk.p[k] ?? BASE[k]; v = Array.isArray(x) ? x.map((q, j) => lerp(q, y[j], f)) : lerp(x, y, f); }
    out[k] = Array.isArray(v) ? v.slice() : v;
  }
  return out;
}

// damped springs per channel, simulated from a recent start so any frame can be rendered on its own
export function springPose(targetAt, u, window = 1.4, dt = 1 / 90) {
  const u0 = Math.max(0, u - window); let cur = targetAt(u0); const vel = {};
  for (const k in cur) vel[k] = Array.isArray(cur[k]) ? cur[k].map(() => 0) : 0;
  for (let s = u0 + dt; s <= u + 1e-6; s += dt) {
    const tg = targetAt(s);
    for (const k in tg) { const [w, z] = SPRING[GROUP[k]] || [25, 0.8];
      const step = (x, v, g) => { const a = w * w * (g - x) - 2 * z * w * v; v += a * dt; return [x + v * dt, v]; };
      if (Array.isArray(tg[k])) for (let j = 0; j < tg[k].length; j++) { const [x, v] = step(cur[k][j], vel[k][j], tg[k][j]); cur[k][j] = x; vel[k][j] = v; }
      else { const [x, v] = step(cur[k], vel[k], tg[k]); cur[k] = x; vel[k] = v; } }
  }
  return cur;
}

// smooth 1D noise
const hash = n => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
export const noise1 = x => { const i = Math.floor(x), f = x - i, u = f * f * (3 - 2 * f); return lerp(hash(i), hash(i + 1), u) * 2 - 1; };

// "alive" layer: breathing (chest, shoulders; arms drag behind), weight shift with counter-tilt, idle gaze, finger fidgets
export function alive(p, t, k = 1, o = {}) {
  if (k <= 0) return p;
  const br = o.breathPeriod || 3.8, ph = TAU * t / br, b = Math.sin(ph), bd = Math.sin(ph - 0.6);
  p.breathe += k * (o.deep ? 0.028 : 0.016) * b;
  p.shR[0] -= k * 0.025 * bd; p.shL[0] += k * 0.025 * bd; p.head[2] -= k * 0.02 * bd;
  // weight shift every ~4.5 s: hips move to one leg, pelvis tilts, spine compensates, free knee relaxes
  const w = Math.tanh(2.2 * Math.sin(TAU * (t + 0.7) / 9.0)) * k * (o.weight ?? 1);
  p.sway += 0.035 * w; p.roll += 0.06 * w; p.lean2 -= 0.045 * w;
  if (w > 0) p.knL += 0.12 * w; else p.knR -= 0.12 * w;
  p.hipsY -= 0.012 * Math.abs(w);
  // gaze: slow drifts with occasional quick saccade-like turns
  const gz = noise1(t * 0.35 + 3) * 0.16 + (noise1(t * 0.12 + 9) > 0.55 ? 0.12 : 0);
  p.head[1] += k * gz * (o.gaze ?? 1); p.head[0] += k * 0.03 * noise1(t * 0.4 + 1);
  p.curlR += k * 0.12 * noise1(t * 0.5 + 4); p.curlL += k * 0.12 * noise1(t * 0.45 + 7);
  p.shR[2] += k * 0.03 * noise1(t * 0.3 + 2); p.shL[2] += k * 0.03 * noise1(t * 0.3 + 5);
  return p;
}

// head look-at: dir is the target direction in the character's own frame (x forward, z right)
export function lookAt(p, dir, wgt = 1) {
  const yaw = Math.atan2(-dir.z, dir.x), pitch = Math.atan2(dir.y, Math.hypot(dir.x, dir.z));
  p.head[1] = lerp(p.head[1], cl(yaw, -1.2, 1.2), wgt); p.head[2] = lerp(p.head[2], cl(pitch, -0.6, 0.85), wgt);
  p.twist += wgt * 0.25 * cl(yaw, -1.2, 1.2);                       // the chest helps turn
  return p;
}

// walk cycle by the contact method: phase 0 = right heel contact, 0.5 = left heel contact
export function walkPose(ph, k = 1) {
  const c = Math.cos(TAU * ph), s = Math.sin(TAU * ph), stance = q => ((q % 1) + 1) % 1 < 0.5;
  const leg = (q, side) => { const f = ((q % 1) + 1) % 1; const th = 0.42 * Math.cos(TAU * f);
    const kn = f < 0.5 ? 0.08 + 0.22 * Math.sin(Math.PI * f / 0.5) ** 2 * (f < 0.25 ? 1 : 0.5) : 0.15 + 0.95 * Math.sin(Math.PI * (f - 0.5) / 0.5) ** 1.4;
    return { ['th' + side]: th * k, ['kn' + side]: kn * k }; };
  return P({ ...leg(ph, 'R'), ...leg(ph + 0.5, 'L'),
    hipsY: (-0.012 - 0.026 * Math.cos(TAU * 2 * (ph - 0.12))) * k, twist: -0.1 * c * k, roll: 0.05 * s * k, sway: 0.02 * s * k,
    shR: [-0.12, 0, -0.38 * c * k], shL: [0.12, 0, 0.38 * c * k], elR: 0.25 + 0.2 * Math.max(0, -c) * k, elL: 0.25 + 0.2 * Math.max(0, c) * k,
    head: [0, 0, 0.03 * Math.cos(TAU * 2 * (ph - 0.12))], lean: -0.04 * k, curlR: 0.5, curlL: 0.5 });
}
// run / sprint: flight phase, foot lands under the body, strong lean and arm pump; drive = 1 at the start (low, short steps)
export function runPose(ph, k = 1, drive = 0) {
  const c = Math.cos(TAU * ph), s = Math.sin(TAU * ph);
  const leg = (q, side) => { const f = ((q % 1) + 1) % 1; const th = 0.35 + 0.75 * Math.cos(TAU * f) * (1 - 0.3 * drive);
    const kn = f < 0.4 ? 0.35 + 0.35 * Math.sin(Math.PI * f / 0.4) : 0.4 + 1.55 * Math.sin(Math.PI * (f - 0.4) / 0.6) ** 1.2;
    return { ['th' + side]: th * k, ['kn' + side]: kn * k }; };
  return P({ ...leg(ph, 'R'), ...leg(ph + 0.5, 'L'),
    hipsY: (-0.08 - 0.05 * drive + 0.05 * Math.abs(Math.cos(TAU * 2 * (ph - 0.25)))) * k, lean: (-0.32 - 0.5 * drive) * k, twist: -0.16 * c * k, roll: 0.04 * s * k,
    shR: [-0.15, 0, -1.05 * c * k], shL: [0.15, 0, 1.05 * c * k], elR: 1.45, elL: 1.45, curlR: 1.1, curlL: 1.1, head: [0, 0, 0.15 + 0.35 * drive] });
}

// blinks: natural every ~3–5 s (100–150 ms), plus forced ones
export function blinkAt(t, forced = []) {
  let c = 0; const close = (t0, d = 0.14) => { const u = (t - t0) / d; if (u > 0 && u < 1) c = Math.max(c, Math.sin(Math.PI * u)); };
  for (let i = Math.floor(t / 4) - 1; i <= Math.floor(t / 4) + 1; i++) close(i * 4 + 1 + hash(i) * 2.2);
  for (const f of forced) close(f.t, f.d || 0.14);
  return c;
}
