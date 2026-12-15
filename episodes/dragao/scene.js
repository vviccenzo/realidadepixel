import { THREE } from '../../common/materials.js';
import { BaseScene } from '../../common/scenebase.js';
import { buildCharacter, applyPose } from '../../common/character.js';
import { HERO, buildDragon, buildCity, NSEG, radiusAt, addTransformParts, LEG_SEG, buildCubes, buildBoneTest, buildPtero } from './models.js';
import { B, growAt, G0 } from './timeline.js';
import { mesh } from '../../common/geom.js';
import { ramp } from '../../common/materials.js';

const lerp = (a, b, u) => a + (b - a) * u, cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), sm = u => { u = cl(u); return u * u * (3 - 2 * u); };
const mixPose = (a, b, u) => { const o = {}; for (const k of new Set([...Object.keys(a), ...Object.keys(b)])) { const x = a[k] ?? b[k], y = b[k] ?? a[k]; o[k] = Array.isArray(x) ? x.map((v, i) => lerp(v, y[i], u)) : lerp(x, y, u); } return o; };
export const IDLE = { shR: [-0.12, 0, 0.05], elR: 0.15, shL: [0.12, 0, 0.05], elL: 0.15, curlR: 0.35, curlL: 0.35 };
export const LOOKHAND = { head: [0, 0.08, -0.32], shR: [-0.3, 0, 0.95], elR: 1.25, wrR: [1.3, 0, 0.15], curlR: 0.3, shL: [0.12, 0, 0.1], elL: 0.3, thR: 0.05, knR: 0.1 };
export const BEAST = { lean: -0.12, head: [0, 0, 0.35], shR: [-0.9, 0, 0.45], elR: 0.9, wrR: [0, 0, 0.5], curlR: 1.1, shL: [0.9, 0, 0.45], elL: 0.9, wrL: [0, 0, 0.5], curlL: 1.1, thSpreadR: 0.12, thSpreadL: 0.12 };   // standing roar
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
function alive(p, pt) { const o = JSON.parse(JSON.stringify(p)); o.breathe = 0.012 * S(pt * TAU / 3.6); const w = S(pt * TAU / 5.3); o.sway = (o.sway || 0) + 0.012 * w; o.head = o.head || [0, 0, 0]; o.head[1] += 0.08 * S(pt * TAU / 6.3); return o; }
const BASE = { hipsY: 0, lean: 0, twist: 0, sway: 0, head: [0, 0, 0], shR: [-0.12, 0, 0], shL: [0.12, 0, 0], elR: 0.12, elL: 0.12, wrR: [0, 0, 0], wrL: [0, 0, 0], curlR: 0.15, curlL: 0.15, thumbR: 0.2, thumbL: 0.2, thR: 0, knR: 0, thL: 0, knL: 0 };
const full = tr => tr.map(([a, P, d]) => [a, { ...BASE, ...P }, d]);
const TRACK = full([[0, IDLE], [1.05, IDLE], [1.65, LOOKHAND, 0.55], [4.85, LOOKHAND], [5.35, BEAST, 0.45], [99, BEAST]]);

// flying pose (metres, full size): head raised on an S-neck, level chest, tail curling down and around
const CEN = new THREE.Vector3(-25, 108, -80), FWD = new THREE.Vector3(-0.37, 0, 0.93), SIDE = new THREE.Vector3(0.93, 0, 0.37), UP = new THREE.Vector3(0, 1, 0);
const KEYS = [[0, 46, 30, 0], [0.08, 42, 14, 6], [0.17, 28, 6, 4], [0.26, 12, 1, 0], [0.36, -4, -1, 0], [0.5, -26, -10, 8], [0.64, -44, -24, 22], [0.78, -40, -38, 40], [0.9, -22, -42, 38], [1, -12, -36, 26]];
function curveAt(t) {
  const pts = KEYS.map(([u, f, y, sd]) => { const w = Math.max(0, Math.abs(u - 0.3) - 0.05);
    return CEN.clone().addScaledVector(FWD, f).addScaledVector(UP, y + 6 * w * Math.sin(t * 1.3 - u * 7)).addScaledVector(SIDE, sd + 10 * w * Math.sin(t * 0.9 - u * 6)); });
  return new THREE.CatmullRomCurve3(pts, false, 'centripetal');
}
const HERO_CHEST = new THREE.Vector3(0.1, 1.15, 0);
export const UC = 0.3;   // the chest, the point that stays put while the body scales around it
const rL = radiusAt((LEG_SEG + 1) / NSEG), STAND = 3.25 * rL, KNEEL = 1.75 * rL, LIE = 0.92 * rL;
// fall state at time t
export function fallState(t) {
  const F = B.fall, a = sm((t - F.start) / (F.touch - F.start)), b = sm((t - F.touch) / (F.slam0 - F.touch)), c = cl((t - F.slam0) / (F.slam1 - F.slam0)) ** 2, d = sm((t - F.slam1) / (F.end - F.slam1));
  return { on: t >= F.start, drop: a, buckle: b, slam: c, settle: d, crack: t >= F.crack };
}
const V = () => new THREE.Vector3();
export class Mechanism extends BaseScene {
  constructor(canvas, T) {
    super(canvas, T);
    const s = this.scene;
    const ch = buildCharacter(HERO); this.ch = ch; s.add(ch.root);
    this.city = buildCity(); s.add(this.city);
    this.P = addTransformParts(ch.J);
    if (ch.J.scarfTail) ch.J.scarfTail.visible = false;   // only the collar of the scarf: no tail popping in from behind
    // the cowlick (the hair spike on top) gives way to the horns
    ch.J.head.traverse(o => { if (o.isMesh && !this.cowlick) { o.geometry.computeBoundingBox(); if (o.geometry.boundingBox.max.y > 0.3) this.cowlick = o; } });
    const sh = mesh(new THREE.CircleGeometry(0.42, 20).scale(1, 1, 0.7).rotateX(-Math.PI / 2), ramp('ink', { bias: 0.03, noOutline: true }), 0.05, 0.03, 0); ch.root.add(sh); this.heroShadow = sh;
    this.heroMats = []; ch.root.traverse(o => { if (o.isMesh && o.material.uniforms?.ghost && !this.heroMats.includes(o.material)) this.heroMats.push(o.material); });
    const d = buildDragon(); s.add(d.root); s.add(d.shadow); this.dr = d;
    this.dragMats = []; d.root.traverse(o => { if (o.isMesh && o.material.uniforms?.ghost && !this.dragMats.includes(o.material) && !this.heroMats.includes(o.material)) this.dragMats.push(o.material); });
    // explanation props
    this.cubes = buildCubes(); this.cubes.root.position.set(40.5, 0, -18); s.add(this.cubes.root);
    this.boneT = buildBoneTest(); this.boneT.root.position.set(30, 0, -14); s.add(this.boneT.root);
    this.ptero = buildPtero(); s.add(this.ptero);
    // ground cracks around the impact (grow after the slam)
    this.cracks = new THREE.Group(); s.add(this.cracks);
    for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2 + Math.sin(i * 7) * 0.2, L = 30 + (i % 3) * 18; const g = new THREE.Group(); g.rotation.y = a;
      for (let k = 0; k < 4; k++) { const seg = mesh(new THREE.BoxGeometry(L / 4 + 1, 0.12, 1.6 - k * 0.3), ramp('ink', { bias: -0.05 }), (k + 0.5) * L / 4, 0.12, Math.sin(i + k * 2.1) * 2.5); seg.rotation.y = Math.sin(i * 3 + k) * 0.35; g.add(seg); }
      this.cracks.add(g); }
    this.cracks.visible = false;
    const J = ch.J;
    this.anchor('chestH', J.spine, [0.09, 0.32, 0]); this.anchor('palmR', J.handR, [0, -0.06, 0]); this.anchor('elR', J.elR, [0, -0.15, 0]);
    this.anchor('eyeR', J.head, [0.1, 0.1, 0.04]); this.anchor('eyeL', J.head, [0.1, 0.1, -0.04]); this.anchor('hornR', this.P.horns[1], [-0.04, 0.15, 0]);
    this.anchor('tailTip', this.P.tail[9], [0, 0.05, 0]); this.anchor('hipsW', J.hips, [0, 0.0, 0]); this.anchor('wingTip', this.P.wings[0].children[0], [-9, 5, -1.5]);
    this.anchor('heroHead', J.head, [0, 0.3, 0]); this.anchor('cube1', this.cubes.small, [0, 0.5, 0]); this.anchor('cube10', this.cubes.big, [0, 10, 5]); this.anchor('boneMid', this.boneT.bone, [0, 1.9, 0.3]); this.anchor('block', this.boneT.block, [0, 0.6, 0]); this.anchor('ptero', this.ptero, [0, 0.5, 1]);
    this.anchor('dhead', d.head, [0, 0.4, 0.6]); this.anchor('dmid', d.segs[26], [0, 0, 0]); this.anchor('dknee', d.legs[2].userData.knee, [0, 0, 0]);
  }
  dragonChest() { return this._chest || V(); }
  // ---------- camera: one continuous move through the transformation ----------
  shot(name, t) {
    const W = n => this.anchors[n].getWorldPosition(V());
    const u = (a, b) => cl((t - a) / (b - a));
    switch (name) {
      case 'full': return { tx: 0.15, ty: 1.42, tz: 0, d: 5.9 - 0.4 * sm(u(0, 1.7)), az: 52, el: 2 };
      case 'hand': { const p = W('palmR'); return { tx: p.x - 0.02, ty: p.y + 0.02, tz: p.z, d: 1.2 - 0.12 * u(1.6, 3.2), az: 56, el: 8 }; }
      case 'face': { const p = W('eyeR').add(W('eyeL')).multiplyScalar(0.5); return { tx: p.x - 0.02, ty: p.y + 0.05, tz: p.z, d: 1.3 - 0.1 * u(3.2, 4.8), az: 62, el: 5 }; }
      case 'back': { const p = W('hipsW'); return { tx: p.x - 0.15, ty: p.y + 0.42, tz: p.z, d: 3.6 + 0.4 * u(4.8, 6.8), az: -40 + 8 * u(4.8, 6.8), el: 9 }; }
      case 'grow': { const g = growAt(t), lg = Math.log(g / G0) / Math.log(1 / G0), c = this.dragonChest();
        const o = { tx: c.x, ty: c.y + 10 * g, tz: c.z, d: 4.4 + 420 * g, az: -32 + 72 * sm(lg), el: 9 - 21 * sm(lg) };
        const camY = o.ty + Math.sin(o.el * Math.PI / 180) * o.d; if (camY < 1.4) o.el = Math.asin((1.4 - o.ty) / o.d) * 180 / Math.PI; return o; }
      case 'hold': { const k = u(9.8, 10.75); return this.look([305 - 16 * k, 6, 300 - 16 * k], [-24, 112, -74]); }
      case 'fall1': return this.look([300, 6, 296], [-25, 78, -82]);
      case 'fall2': { const p = W('dknee'), k = u(11.27, 11.92), dd = 82 - 14 * k; return this.look([p.x + SIDE.x * dd + FWD.x * 25, 3, p.z + SIDE.z * dd + FWD.z * 25], [p.x, Math.max(8, p.y) + 9, p.z]); }
      case 'fall3': { const k = u(11.92, 12.6); return this.look([190 - 12 * k, 48, 150 - 10 * k], [-30, 6, -84]); }
      case 'massa': { const k = u(15.45, 21.6); return this.look([2 - 2 * k, 3 + 0.4 * k, -2 - 2 * k], [-22, 5, -21.5]); }
      case 'cubes': { const k = u(21.6, 26); return this.look([44.5 + 2 * k, 9, 38 - 4 * k], [44.5, 5, -19]); }
      case 'bone': { const k = u(26, 28.6); return this.look([36.5 - k, 3.2, -2 - k], [30, 2.8, -14]); }
      case 'voo': { const k = u(28.6, 34.2); return this.look([305 - 20 * k, 6, 300 - 20 * k], [-24, 104 - 30 * sm(u(31.5, 34.2)), -74]); }
      case 'loop': return { tx: 0.15, ty: 1.42, tz: 0, d: 5.9, az: 52, el: 2 };
      case 'end': { const k = u(12.6, 14.4); return this.look([178 - 22 * k, 52 + 6 * k, 140 - 14 * k], [-30, 24, -84]); }
    }
  }
  look(pos, tgt) { const d = Math.hypot(pos[0] - tgt[0], pos[1] - tgt[1], pos[2] - tgt[2]); return { tx: tgt[0], ty: tgt[1], tz: tgt[2], d, az: Math.atan2(pos[0] - tgt[0], pos[2] - tgt[2]) * 180 / Math.PI, el: Math.asin((pos[1] - tgt[1]) / d) * 180 / Math.PI }; }
  setCamera(t, k) {
    if (k && k.__sheet) return super.setCamera(t, k);
    this.update(t);
    const S = B.shots; let i = 0; while (i < S.length - 1 && S[i + 1][0] <= t) i++;
    let o = this.shot(S[i][1], t);
    const nx = S[i + 1];
    if (nx && nx[2] > 0 && t > nx[0] - nx[2] / 2) {   // blend into the next shot (continuous move)
      const w = sm((t - (nx[0] - nx[2] / 2)) / nx[2]), q = this.shot(nx[1], t);
      o = { tx: lerp(o.tx, q.tx, w), ty: lerp(o.ty, q.ty, w), tz: lerp(o.tz, q.tz, w), d: Math.exp(lerp(Math.log(o.d), Math.log(q.d), w)), az: lerp(o.az, q.az, w), el: lerp(o.el, q.el, w) };
    }
    const pv = S[i]; if (pv[2] > 0 && t < pv[0] + pv[2] / 2 && i > 0) {
      const w = sm((t - (pv[0] - pv[2] / 2)) / pv[2]), q = this.shot(S[i - 1][1], t);
      o = { tx: lerp(q.tx, o.tx, w), ty: lerp(q.ty, o.ty, w), tz: lerp(q.tz, o.tz, w), d: Math.exp(lerp(Math.log(q.d), Math.log(o.d), w)), az: lerp(q.az, o.az, w), el: lerp(q.el, o.el, w) };
    }
    // impact shake
    const a = t - B.fall.slam1; if (a > 0 && a < 0.7 && t < 13) { const A = 3.2 * (1 - a / 0.7) ** 2; o.tx += A * Math.sin(t * 93); o.ty += A * Math.sin(t * 71 + 1); }
    const a2 = t - B.fall.touch; if (a2 > 0 && a2 < 0.3) { const A = 0.9 * (1 - a2 / 0.3); o.ty += A * Math.sin(t * 80); }
    super.setCamera(t, o);
  }
  poseDragon(d, g, t, F = fallState(t), sink = 0) {
    const C = curveAt(t), qc = C.getPointAt(UC);
    const chest = HERO_CHEST.clone().lerp(qc, (g - G0) / (1 - G0));
    const pts = [];
    for (let i = 0; i <= NSEG; i++) {
      const u = i / NSEG, r = radiusAt(u) * g, q = C.getPointAt(u).sub(qc).multiplyScalar(g).add(chest), ground = r * 0.92 + 0.05;
      if (F.on) {
        const cy = chest.y; let shift = F.drop * (cy - STAND) + F.buckle * (STAND - KNEEL) + F.slam * (KNEEL - LIE);
        q.y = q.y - shift; if (F.settle > 0) q.y = lerp(q.y, ground, F.settle * (u < UC ? 1 : 0.8));
      }
      q.y -= sink; q.y = Math.max(q.y, ground);
      pts.push([q, r]);
    }
    this._chest = pts[Math.round(UC * NSEG)][0].clone();
    d.segs.forEach((sg, i) => { const [p, r] = pts[i + 1], [pn] = pts[i]; sg.position.copy(p); sg.lookAt(pn); sg.scale.setScalar(r); sg.visible = g > 0.004; });
    const [h0, r0] = pts[0], [h1] = pts[1], dir = h0.clone().sub(h1).normalize();
    d.head.position.copy(h0).addScaledVector(dir, r0 * 0.6); d.head.lookAt(d.head.position.clone().add(dir)); d.head.scale.setScalar(r0 * 2.3); d.head.visible = g > 0.004;
    if (F.settle > 0) { d.head.rotateX(0.3 * F.settle); d.head.position.y = Math.max(d.head.position.y, r0 * 1.1); }
    // jaw: breathing, wide roar, pain at the crack
    const roar = Math.max(sm((t - (B.roar - 0.1)) / 0.2) * (1 - sm((t - (B.roar + 0.7)) / 0.3)), F.crack && t < B.fall.end ? 1 - F.settle * 0.7 : 0);
    d.head.userData.jaw.rotation.x = 0.3 + 0.12 * Math.sin(t * 2.1) + 0.45 * roar;
    // wings: beat in the air, flare up to brake on landing, slam down flat on impact
    const flap = Math.sin(t * (sink > 0 ? 7 : 3.2));
    d.wings.forEach((w, k) => { const sd = k ? 1 : -1;
      let z = 0.45 * flap; if (F.on) { z = lerp(z, 0.95, F.drop); z = lerp(z, 0.6, F.buckle); z = lerp(z, -0.38, F.slam); }
      w.rotation.set(0, sd * (0.1 + 0.25 * (F.on ? F.drop : 0)), sd * z); });
    // legs: hang in flight, take the weight, buckle outwards, snap
    d.legs.forEach((l, k) => { const sd = k < 2 ? -1 : 1, hind = k % 2 === 0, { knee, shards } = l.userData;
      const b = F.on ? F.buckle + F.slam * 0.6 : 0;
      l.rotation.set(hind ? 0.15 * (1 - (F.on ? F.drop : 0)) + 0.5 * b : 0.3, 0, sd * (hind ? 0.05 + 0.9 * b : 0.2 + 0.9 * b));
      knee.rotation.set(hind ? -0.25 - 1.4 * b : 0.2 - 0.8 * b, 0, -sd * 0.4 * b);
      if (shards.children.length) { shards.visible = F.crack; shards.scale.setScalar(F.crack ? Math.min(1.25, 0.3 + (t - B.fall.crack) * 6) : 0.01); } });
    // contact shadow: under the chest, dithered lighter the higher it flies
    const c = this._chest, h = Math.max(0, c.y - LIE * g);
    d.shadow.position.set(c.x, 0.08, c.z); d.shadow.scale.set(radiusAt(UC) * g * (2.6 + h / (60 * g + 1) * 0.3), 1, radiusAt(UC) * g * (4.2 + h / (60 * g + 1) * 0.3)); d.shadow.rotation.y = Math.atan2(FWD.x, FWD.z);
    d.shadow.material.uniforms.ghost.value = g < 0.005 ? 0 : cl(0.85 - h / (420 * g + 2));
    d.shadow.visible = g > 0.005;
  }
  update(tReal) {
    const X = B.ex, inS = k => tReal >= X[k][0] && tReal < X[k][1];
    // which "time" the hero and the dragon live in for each part of the explanation
    let t = tReal, dT = tReal, heroAt = [0, 0, 0, 0], heroOn = true, dragOn = true, fly = false;
    if (inS('massa')) { t = 0.3; dT = 12.55; heroAt = [-22, 0, -20, 2.39]; }
    else if (inS('ossos')) { t = 0.3; dT = 12.55; dragOn = false; heroAt = [39.0, 0, -17.8, -0.25]; }
    else if (inS('voo')) { heroOn = false; fly = true; }
    else if (tReal >= X.escada[0] && tReal < X.loop[0]) { heroOn = false; dragOn = false; }
    else if (inS('loop')) { t = 0; dragOn = false; }
    this.ch.root.position.set(heroAt[0], heroAt[1], heroAt[2]); this.ch.root.rotation.y = heroAt[3];
    const pt = this.T.procTime(tReal), g = fly ? 1 : growAt(dT);
    applyPose(this.ch.J, alive(sample(TRACK, t, 1.0), pt));
    // scales spread from the fingertips up the arm, to the neck
    for (const pl of this.P.plates) { const t0 = B.scales[0] + pl.userData.t * 1.6, k = sm((t - t0) / 0.14); pl.visible = k > 0.01; pl.scale.setScalar(Math.max(0.01, k * (1 + 0.25 * Math.max(0, 1 - Math.abs(t - t0 - 0.1) * 8)))); }
    const ek = sm((t - B.eyes[0]) / (B.eyes[1] - B.eyes[0])); for (const e of this.P.eyes) e.scale.setScalar(Math.max(0.001, ek));
    const hk = sm((t - B.horns[0]) / (B.horns[1] - B.horns[0])); for (const h of this.P.horns) h.scale.setScalar(Math.max(0.001, hk * (1 + 0.12 * Math.sin(Math.min(1, hk) * Math.PI))));
    if (this.cowlick) this.cowlick.scale.setScalar(Math.max(0.001, 1 - hk));
    this.P.crest.forEach((c, i) => c.scale.setScalar(Math.max(0.001, sm((t - (B.crest[0] + i * 0.07)) / 0.14) * 1.15)));
    // tail grows out continuously, one segment after another, then curls and sways
    const tk = cl((t - B.tail[0]) / (B.tail[1] - B.tail[0])), n = this.P.tail.length; let prev = 1;
    this.P.tail.forEach((sg, i) => { const w = Math.max(0.001, sm(tk * (n + 2) - i)), s = w / prev; prev = w; sg.scale.setScalar(s);
      sg.rotation.set(0.1 * Math.sin(t * 6 - i * 0.6) * tk, 0, (i ? -0.2 * tk : 0) + 0.1 * Math.sin(t * 4.5 - i * 0.5) * tk); });
    // wings unfold from the shoulder blades
    const wk = sm((t - B.wings[0]) / (B.wings[1] - B.wings[0]));
    this.P.wings.forEach((w, k) => { w.scale.setScalar(Math.max(0.001, 0.07 * wk)); w.rotation.set(0, Math.PI / 2, (k ? 1 : -1) * (0.25 * Math.sin(t * 5) * wk) - 0.5 * (1 - wk)); });
    // the hero dissolves into the dragon (dithered cross-fade, same size, same place)
    const gh = 1 - sm((t - B.morph[0]) / (B.morph[1] - B.morph[0])), dg = sm((t - B.morph[0] - 0.05) / (B.morph[1] - B.morph[0]));
    for (const mt of this.heroMats) mt.uniforms.ghost.value = gh;
    this.heroShadow.material.uniforms.ghost.value = 0.75 * gh;
    this.ch.root.visible = heroOn && gh > 0.01;
    const dg2 = sm((dT - B.morph[0] - 0.05) / (B.morph[1] - B.morph[0]));
    for (const mt of this.dragMats) mt.uniforms.ghost.value = dT < B.morph[0] ? 0 : dg2;
    this.dr.root.visible = dragOn && dT >= B.morph[0]; this.dr.shadow.visible = this.dr.root.visible;
    if (fly) this.poseDragon(this.dr, 1, tReal, { on: false }, 55 * sm((tReal - 31.5) / 2.7));
    else this.poseDragon(this.dr, g, dT === tReal ? tReal : dT, fallState(dT));
    if (!dragOn) this.dr.shadow.visible = false;
    // square-cube demo: the face grid (area), then the layers fill (volume = weight)
    const c = this.cubes, oss = inS('ossos'); c.root.visible = oss && tReal < 26;
    c.face.visible = tReal >= 22.2; c.layers.forEach((L, k) => L.visible = tReal >= 23.0 + k * 0.14);
    // bone under load: the block drops, presses, the bone cracks and bursts
    const bt = this.boneT; bt.root.visible = oss && tReal >= 26;
    const land = 26.45, by = 4.2 + Math.max(0, 6 * (1 - sm((tReal - 26.1) / (land - 26.1)))) - (tReal > 27.0 ? 1.2 * sm((tReal - 27.0) / 0.15) : 0);
    bt.block.position.y = by; bt.block.scale.setScalar(1 + 0.5 * sm((tReal - 26.6) / 0.35));
    bt.bone.scale.set(1, tReal > 27.0 ? 1 - 0.32 * sm((tReal - 27.0) / 0.15) : 1 - 0.02 * Math.sin(tReal * 60) * cl((tReal - 26.6) * 3), 1);
    bt.cracks.visible = tReal > 26.75; bt.cracks.scale.set(1, cl((tReal - 26.75) / 0.25), 1);
    bt.shards.visible = tReal > 27.0 && tReal < 28.4; bt.shards.children.forEach(sh => { const a = tReal - 27.0; sh.position.set(sh.userData.dir.x * a * 4, 1.9 + sh.userData.dir.y * a * 4 - 5 * a * a, sh.userData.dir.z * a * 4); sh.rotation.set(a * 9, a * 7, 0); });
    // the real flyer crosses in front of the dragon
    this.ptero.visible = fly;
    if (fly) { const a = tReal - X.voo[0]; const w = -30 + 8 * a; this.ptero.position.set(157 + 0.75 * w, 78 + Math.sin(a * 2) * 2, 132 - 0.66 * w); this.ptero.rotation.set(0, 2.29, Math.sin(a * 2) * 0.1); this.ptero.scale.setScalar(1);
      this.ptero.userData.wings.forEach((w, k) => w.rotation.set(0, 0, (k ? 1 : -1) * 0.5 * Math.sin(a * 5))); }
    // impact: cracks spread on the ground
    const ca = dT - B.fall.slam1; this.cracks.visible = ca > 0;
    if (ca > 0) { const c = this._chest; this.cracks.position.set(c.x, 0, c.z); this.cracks.children.forEach((gq, i) => gq.scale.set(Math.min(1, ca * 3.5 + 0.2) * (1 + (i % 3) * 0.2), 1, 1)); }
    return {};
  }
}
