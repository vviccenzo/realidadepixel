// The hunter's performance, scene by scene: keyframed actions (with anticipation, overshoot and settle),
// walk/run cycles, look-at targets, items in hand, eyelids and cat eyes.
import { P, BASE, mixPose, sampleClip, alive, lookAt, walkPose, runPose, blinkAt, noise1 } from './anim.js';

const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), sm = u => { u = cl(u); return u * u * (3 - 2 * u); }, lerp = (a, b, u) => a + (b - a) * u;
const K = (t, p, e = 'io') => ({ t, p: P(p), e });

// ---- poses ----
const IDLE = { shR: [-0.14, 0, 0.06], elR: 0.18, shL: [0.14, 0, 0.06], elL: 0.18 };
const GUARD = { lean: -0.1, hipsY: -0.08, shR: [-0.25, 0, 1.0], elR: 0.6, wrR: [0, 0, 0.25], curlR: 1.3, shL: [0.3, 0, 0.55], elL: 0.75, curlL: 0.8,
  thR: 0.35, knR: 0.35, thL: -0.3, knL: 0.25, head: [0, 0, 0.08] };

// hook: slow blink, eyes ignite, then draw the sword from the back
const HOOK = [K(0, IDLE), K(1.9, IDLE),
  K(2.05, { ...IDLE, lean: -0.04, hipsY: -0.04, shR: [-0.1, 0, -0.25], elR: 0.3, head: [0, 0.35, 0.05], knR: 0.12, knL: 0.12 }, 'out'),       // anticipation: dip, look to the hilt
  K(2.25, { lean: -0.02, twist: -0.12, shR: [-0.4, 0, 2.75], elR: 2.3, wrR: [0, 0, 0.4], curlR: 0.2, shL: [0.2, 0, 0.2], elL: 0.3, head: [0, 0.4, 0.15], hipsY: -0.03 }, 'io'),   // reach over the shoulder
  K(2.4, { lean: -0.02, twist: -0.12, shR: [-0.4, 0, 2.75], elR: 2.3, wrR: [0, 0, 0.4], curlR: 1.35, shL: [0.2, 0, 0.2], elL: 0.3, head: [0, 0.3, 0.15], hipsY: -0.03 }, 'snap'), // grab
  K(2.62, { lean: 0.04, twist: 0.05, shR: [-0.3, 0, 2.5], elR: 0.9, wrR: [0, 0, -0.5], curlR: 1.35, shL: [0.3, 0, 0.4], elL: 0.5, head: [0, 0.05, 0.2], hipsY: -0.02 }, 'out'), // pull out in an arc
  K(2.9, GUARD, 'back'), K(3.6, { ...GUARD, hipsY: -0.06 }, 'io')];                                                                           // cut down into guard, overshoot, settle

// ask: walk, then the toe catches, he pitches forward, flails, catches himself with a big step and straightens
const TRIP = [K(0, {}), K(0.12, { thR: -0.55, knR: 0.6, thL: 0.55, knL: 0.15, lean: -0.4, shR: [-0.5, 0, 0.9], shL: [0.4, 0, -0.4], elR: 0.4, elL: 0.6, head: [0, 0, 0.3] }, 'in'),
  K(0.32, { thR: -0.2, knR: 0.9, thL: 0.25, knL: 0.3, lean: -0.85, hipsY: -0.1, shR: [-1.0, 0, 1.6], shL: [1.1, 0, 2.2], elR: 0.3, elL: 0.5, head: [0, -0.1, 0.55], curlR: 0.05, curlL: 0.05 }, 'io'),
  K(0.55, { thR: 1.15, knR: 0.55, thL: -0.45, knL: 0.45, lean: -0.5, hipsY: -0.16, shR: [-1.4, 0, 0.3], shL: [1.4, 0, 0.9], elR: 0.2, elL: 0.2, head: [0, 0, 0.35], curlR: 0.05, curlL: 0.05 }, 'out'),
  K(0.9, { thR: 0.6, knR: 0.5, thL: -0.2, knL: 0.35, lean: -0.15, hipsY: -0.12, shR: [-1.15, 0, 0.2], shL: [1.15, 0, 0.3], elR: 0.25, elL: 0.25, head: [0, 0, 0.1], curlR: 0.2, curlL: 0.2 }, 'back'),
  K(1.4, { thR: 0.25, knR: 0.2, thL: -0.1, knL: 0.15, lean: -0.05, hipsY: -0.04, shR: [-0.3, 0, 0.1], shL: [0.3, 0, 0.1], elR: 0.3, elL: 0.3, head: [0, 0.25, -0.05] }, 'io')];

// eye drops: tilt the head back, raise the dropper, two drops with reflex blinks, lower it, look around, lock on the friend
const DROP = [K(0, IDLE), K(0.15, { ...IDLE, head: [0, 0, 0.3], lean: 0.05 }, 'out'), K(0.42, { shR: [-0.35, 0, 0.6], elR: 2.2, wrR: [0, 0, 0.3], curlR: 0.9, head: [0, 0, 0.42], lean: 0.08, shL: [0.12, 0, 0.1], elL: 0.3 }, 'io'),
  K(0.7, { shR: [-0.35, 0, 0.6], elR: 2.2, wrR: [0, 0, 0.3], curlR: 1.25, head: [0, 0, 0.42], lean: 0.08, shL: [0.12, 0, 0.1], elL: 0.3 }, 'snap'),
  K(0.85, { shR: [-0.35, 0, 0.6], elR: 2.2, wrR: [0, 0, 0.3], curlR: 0.9, head: [0, 0, 0.38], lean: 0.08 }, 'io'),
  K(1.05, { shR: [-0.35, 0, 0.6], elR: 2.2, wrR: [0, 0, 0.3], curlR: 1.25, head: [0, 0, 0.42], lean: 0.08 }, 'snap'),
  K(1.45, { ...IDLE, head: [0, 0, 0.0] }, 'io'), K(1.85, { ...IDLE, head: [0, -0.55, 0.05], twist: -0.12 }, 'io'), K(2.35, { ...IDLE, head: [0, 0.55, 0.02], twist: 0.12 }, 'io'), K(2.8, IDLE, 'io')];

// muscle: inhale and lift the shoulders, flex hard (overshoot), effort tremble, re-flex as the arm grows, look at it, then to camera
const FLEX = { shR: [-1.45, -1.57, 0.05], elR: 1.85, curlR: 1.5, shL: [1.45, 1.57, 0.05], elL: 1.85, curlL: 1.5, lean: 0.05, head: [0, 0, 0.12], breathe: 0.02 };
const FLEX2 = { shR: [-1.3, -1.57, 0.15], elR: 2.3, curlR: 1.6, shL: [1.3, 1.57, 0.15], elL: 2.3, curlL: 1.6, lean: 0.14, hipsY: -0.04, head: [0, 0, 0.22], breathe: 0.035, thR: 0.12, knR: 0.15, thL: -0.08, knL: 0.1 };
const MUSCLE = [K(0, IDLE), K(0.8, IDLE), K(1.0, { ...IDLE, breathe: 0.03, shR: [-0.25, 0, -0.2], elR: 0.5, shL: [0.25, 0, -0.2], elL: 0.5, lean: 0.06, hipsY: -0.03, head: [0, 0, -0.08] }, 'io'),
  K(1.3, FLEX, 'back'), K(3.1, { ...FLEX, elR: 1.7, elL: 1.7 }, 'io'), K(3.35, { ...FLEX, elR: 1.3, elL: 1.3, head: [0, -0.75, 0.05] }, 'io'),
  K(3.7, { ...FLEX2, head: [0, -0.8, 0.1] }, 'back'), K(4.5, { ...FLEX2, head: [0, -0.8, 0.1] }, 'io'), K(4.9, FLEX2, 'out'), K(8, FLEX2)];

// heart: hand on chest, slowing breaths
const CHEST = { shL: [0.18, 0, 0.75], elL: 2.15, curlL: 0.45, wrL: [0, 0, 0.2], shR: [-0.14, 0, 0.05], elR: 0.2 };

// reflex: set, "ready" hips up, gun, drive, sprint, hit the wall, fall on the backside, dazed with a hand on the head
const SET1 = { lean: -1.15, hipsY: -0.52, head: [0, 0, 0.8], thR: 1.75, knR: 2.15, thL: 0.95, knL: 1.3, shR: [-0.1, 0, -0.05], elR: 0.0, shL: [0.1, 0, -0.05], elL: 0.0, curlR: 0.2, curlL: 0.2 };
const SET2 = { ...SET1, lean: -1.25, hipsY: -0.36, thR: 1.35, knR: 1.5, thL: 0.6, knL: 0.85, head: [0, 0, 0.7] };
const IMPACT = { lean: 0.55, hipsY: -0.05, head: [0, 0.15, -0.55], shR: [-0.6, 0, 1.6], elR: 0.3, shL: [0.6, 0, 1.4], elL: 0.4, thR: 0.5, knR: 0.3, thL: -0.2, knL: 0.2, curlR: 0.05, curlL: 0.05 };
const FALL = { lean: 0.4, hipsY: -0.45, head: [0, 0.1, -0.2], shR: [-0.5, 0, 0.9], elR: 0.5, shL: [0.5, 0, 0.7], elL: 0.5, thR: 1.25, knR: 1.2, thL: 1.1, knL: 1.3 };
const SIT = { lean: 0.18, hipsY: -0.73, head: [0, 0, 0.0], shR: [-0.3, 0, -0.55], elR: 0.15, shL: [0.3, 0, -0.55], elL: 0.15, thR: 1.45, knR: 0.55, thL: 1.35, knL: 0.85, curlR: 0.1, curlL: 0.1 };
const DAZED = { ...SIT, shR: [-0.35, 0, 2.35], elR: 2.35, wrR: [0, 0, 0.3], curlR: 0.6, head: [0.15, 0.1, -0.1] };
const RECOIL = [K(0, IMPACT), K(0.08, IMPACT, 'snap'), K(0.45, FALL, 'in'), K(0.6, SIT, 'out'), K(0.75, { ...SIT, hipsY: -0.7 }, 'back'), K(1.25, DAZED, 'io'), K(4, DAZED)];

// stairs: crouch (anticipation), arms drive up, tuck in the air, land and absorb, recover; at the top, a shrug
const CROUCH = { thR: 1.0, knR: 1.45, thL: 1.0, knL: 1.45, hipsY: -0.24, lean: -0.35, shR: [-0.15, 0, -0.85], shL: [0.15, 0, -0.85], elR: 0.3, elL: 0.3, head: [0, 0, 0.25] };
const LAUNCH = { thR: -0.1, knR: 0.1, thL: 0.05, knL: 0.15, hipsY: 0.04, lean: -0.15, shR: [-0.15, 0, 2.1], shL: [0.15, 0, 2.1], elR: 0.4, elL: 0.4, head: [0, 0, 0.2] };
const TUCK = { thR: 1.3, knR: 1.7, thL: 0.9, knL: 1.4, hipsY: 0.0, lean: -0.2, shR: [-0.2, 0, 1.1], shL: [0.2, 0, 1.1], elR: 0.6, elL: 0.6, head: [0, 0, 0.1] };
const LAND = { thR: 1.05, knR: 1.5, thL: 1.05, knL: 1.5, hipsY: -0.26, lean: -0.3, shR: [-0.35, 0, 0.75], shL: [0.35, 0, 0.75], elR: 0.4, elL: 0.4, head: [0, 0, 0.05] };
const SHRUG = { shR: [-0.55, 0, 0.35], elR: 1.5, wrR: [0, 0, -0.5], curlR: 0.05, shL: [0.55, 0, 0.35], elL: 1.5, wrL: [0, 0, -0.5], curlL: 0.05, head: [0.2, 0, -0.08], breathe: 0.03 };

// loop: hand to the pocket, raise the phone, see the eyes, startle back
const PHONE = { shR: [-0.15, 0, 1.15], elR: 0.6, wrR: [0, 0, -0.2], curlR: 1.0, shL: [0.12, 0, 0.1], elL: 0.3, head: [0, 0, -0.04] };
const LOOP = [K(0, IDLE), K(0.18, { ...IDLE, shR: [-0.25, 0, -0.35], elR: 0.9, wrR: [0, 0, 0.3], curlR: 0.4, head: [0, 0.2, 0.25] }, 'io'), K(0.32, { ...IDLE, shR: [-0.25, 0, -0.35], elR: 0.9, curlR: 1.1, head: [0, 0.2, 0.25] }, 'snap'),
  K(0.62, PHONE, 'back'), K(1.38, PHONE, 'io'),
  K(1.5, { ...PHONE, hipsY: -0.07, lean: 0.06, head: [0, 0, 0.05], breathe: 0.03 }, 'snap'),
  K(1.75, { ...PHONE, lean: 0.3, hipsY: -0.1, shL: [0.6, 0, 1.6], elL: 2.0, curlL: 0.1, head: [0, 0, -0.3], thL: -0.35, knL: 0.3, thR: 0.25, knR: 0.35 }, 'back'), K(4, { ...PHONE, lean: 0.25, hipsY: -0.1, shL: [0.6, 0, 1.55], elL: 1.95, curlL: 0.1, head: [0, 0, -0.25], thL: -0.35, knL: 0.3, thR: 0.25, knR: 0.35 })];

// ---- the performance: target pose + placement for scene S at scene time u ----
export function heroAt(S, u, t, X) {
  const o = { pose: null, pos: [0, 0, 0], rot: 0, item: null, eyes: 0, lid: 0, armK: 1, on: true, look: null, lookW: 0, aliveK: 1, aliveO: {} };
  switch (S) {
    case 'hook': {
      o.pose = sampleClip(HOOK, u); o.aliveK = u < 2.0 ? 1 : 0.4; o.item = u > 2.4 ? 'sword' : null;
      // slow blink just before the eyes ignite: lids close 0.7–0.95, open 0.95–1.15 with the cat eyes already lit
      const lid = u < 0.7 ? 0 : u < 0.95 ? sm((u - 0.7) / 0.25) : 1 - sm((u - 0.95) / 0.2); o.lid = Math.max(lid, blinkAt(u + 7, []) * (u > 1.6 ? 1 : 0));
      o.eyes = u < 0.95 ? 0 : 1; if (u > 2.95) { o.look = X.monsterHead; o.lookW = 0.5; }
      break; }
    case 'ask': {
      const v = 1.15, tTrip = 1.7, ph = u * 1.0;   // one full cycle per second: 0.5 s per step
      let x = -1.4 + Math.min(u, tTrip) * v;
      if (u < tTrip) o.pose = walkPose(ph);
      else { const d = u - tTrip; o.pose = mixPose(walkPose(tTrip), sampleClip(TRIP, d), sm(d / 0.1)); x += 0.65 * (1 - Math.exp(-d * 3.2)); o.aliveK = 0.2; }
      // arms circle while falling
      if (u > tTrip + 0.15 && u < tTrip + 0.6) { const a = (u - tTrip - 0.15) / 0.45, w = Math.sin(Math.PI * a); o.pose.shR[2] += 0.9 * w * Math.sin(u * 20); o.pose.shL[2] += 0.9 * w * Math.sin(u * 20 + 1.5); }
      o.pos = [x, 0, 0]; o.aliveK = u < tTrip ? 0.15 : o.aliveK; o.lid = blinkAt(u + 3, [{ t: tTrip + 0.05, d: 0.2 }]); o.x = x;
      break; }
    case 'fiction': {
      o.pose = P(IDLE); o.pos = [X.LAB_X - 2.6, 0, 1.4]; o.rot = 0.5; o.look = X.flaskLook(u); o.lookW = 0.85;
      // flinch back at each pour
      for (let i = 0; i < 3; i++) { const t0 = 0.6 + i * 1.1 + 0.5, a = u - t0; if (a > 0 && a < 0.7) { const w = Math.sin(Math.PI * a / 0.7); o.pose.lean += 0.1 * w; o.pose.head[2] -= 0.1 * w; o.pose.shR[2] += 0.15 * w; } }
      o.lid = blinkAt(u + 11, [{ t: 1.12 }, { t: 2.22 }]); break; }
    case 'eyeB': {
      o.pose = sampleClip(DROP, u); o.rot = -0.15; o.item = u > 0.25 && u < 1.5 ? 'dropper' : null; o.aliveK = u < 1.45 ? 0.3 : 0.8;
      o.lid = blinkAt(u + 5, [{ t: 0.72, d: 0.22 }, { t: 1.08, d: 0.22 }]); if (u > 2.7) { o.look = X.friendHead; o.lookW = sm((u - 2.7) / 0.4); }
      break; }
    case 'muscle': {
      o.pose = sampleClip(MUSCLE, u); o.pos = [-7.25, 0, X.TRACK_Z + 0.35]; o.rot = -1.4; o.aliveK = 0.35;
      if (u > 1.35 && u < 3.1) { const tr = 0.035 * Math.sin(u * 47) + 0.02 * Math.sin(u * 31); o.pose.elR += tr; o.pose.elL -= tr; }   // effort tremble
      if (u > 3.75) { const tr = 0.025 * Math.sin(u * 43); o.pose.elR += tr; o.pose.elL += tr; }
      o.armK = 1 + 1.0 * sm((u - 3.4) / 0.9) + 0.07 * Math.sin(Math.max(0, u - 4.3) * 10) * cl(1 - (u - 4.3) / 1.2) * (u > 4.3 ? 1 : 0);
      o.lid = blinkAt(u + 2, [{ t: 1.2, d: 0.25 }]); break; }
    case 'heart': {
      const bpm = u < 2 ? 70 : u < 4 ? 40 : 27; o.pose = P(CHEST); o.pos = [-12.9, 0, X.TRACK_Z + 1.9]; o.rot = -0.9;
      o.aliveO = { breathPeriod: bpm > 60 ? 3.4 : bpm > 30 ? 5.0 : 6.4, deep: bpm < 60, weight: 0.5 };
      o.lid = u > 4.3 ? sm((u - 4.3) / 0.5) * 0.92 : blinkAt(u + 9); o.look = X.heartPos; o.lookW = u < 4.3 ? 0.6 : 0.2; break; }
    case 'reflex': {
      const go = 1.15, hit = 2.3; o.rot = 0; o.aliveK = 0;
      if (u < go) { o.pose = sampleClip([K(0, SET1), K(0.65, SET1), K(0.85, SET2, 'out'), K(2, SET2)], u); o.pose.breathe += 0.02 * Math.sin(u * 7); o.pos = [0, 0, X.TRACK_Z]; }
      else if (u < hit) { const d = u - go, T = hit - go, k = d / T; const x = 4.65 * (k * k * 0.45 + k * 0.55);       // accelerating
        const ph = 1.6 * d + 1.4 * d * d; const drive = cl(1 - d / 0.8); o.pose = mixPose(SET2, runPose(ph, 1, drive), sm(d / 0.12)); o.pos = [x, 0, X.TRACK_Z]; }
      else { const d = u - hit; o.pose = sampleClip(RECOIL, d); const x = 4.65 - 0.65 * (1 - Math.exp(-d * 5));
        if (d > 1.25) { o.pose.head[0] += 0.12 * Math.sin(u * 5.5); o.pose.head[2] += 0.08 * Math.cos(u * 5.5); }       // dizzy head circles
        o.pos = [x, 0, X.TRACK_Z]; o.lid = d < 0.3 ? 1 : blinkAt(u + 4, [{ t: hit + 1.4, d: 0.3 }, { t: hit + 2.0, d: 0.3 }]); }
      if (u < hit) o.lid = blinkAt(u + 6, [{ t: 1.02, d: 0.12 }]);
      break; }
    case 'ladder': {
      // jump k starts at T0+k*1.35: crouch 0.15 s, air 0.42 s, land absorb 0.15, recover 0.3
      const at = i => i < 0 ? [-1.2, 0] : [i * 1.6, 0.7 * (i + 1)], T0 = 0.4, P1 = 1.35;
      const k = cl(Math.floor((u - T0) / P1), -1, 3), d = u - T0 - k * P1;
      let px, py, pose;
      if (k < 0) { [px, py] = at(-1); pose = P(IDLE); }
      else { const A = at(k - 1), Bq = at(k), air = cl((d - 0.15) / 0.42), arc = Math.sin(Math.PI * air) * 0.55 + (Bq[1] - A[1]) * 0;
        px = lerp(A[0], Bq[0], sm(air)); py = lerp(A[1], Bq[1], air) + arc;
        pose = sampleClip([K(0, IDLE), K(0.15, CROUCH, 'out'), K(0.24, LAUNCH, 'snap'), K(0.42, TUCK, 'io'), K(0.57, { ...TUCK, thR: 0.7, knR: 0.6, thL: 0.7, knL: 0.6 }, 'io'), K(0.66, LAND, 'snap'), K(0.98, IDLE, 'io'), K(2, IDLE)], d);
        if (k === 3 && d > 1.0) pose = mixPose(pose, P(SHRUG), sm((d - 1.0) / 0.3)); }
      o.pose = pose; o.pos = [X.STAIRS_X + px, py, 0.2]; o.aliveK = 0.25; o.lid = blinkAt(u + 1, [{ t: T0 + 3 * P1 + 1.05, d: 0.2 }]);
      break; }
    case 'loop': {
      o.pose = sampleClip(LOOP, u); o.item = u > 0.32 ? 'phone' : null; o.aliveK = u < 1.4 ? 0.6 : 0.2; o.look = u > 1.3 ? X.monsterHead : null; o.lookW = 0.7;
      o.pos = [-0.3 * sm((u - 1.45) / 0.4), 0, 0]; o.lid = blinkAt(u + 8, [{ t: 1.42, d: 0.1 }]); break; }
    default: o.on = false; o.pose = P(IDLE);
  }
  return o;
}
export { BASE };
