import { THREE, ramp } from '../../common/materials.js';
import { BaseScene } from '../../common/scenebase.js';
import { buildCharacter, applyPose } from '../../common/character.js';
import { protagonist } from '../../common/protagonist.js';
import { mesh } from '../../common/geom.js';
import { HERO, addHunterGear, addCatEyes, buildSword, buildPhone, buildDropper, buildForest, buildMonster, buildLab, buildVirus, buildCell, buildEye, buildTrack, buildStairs } from './models.js';
import { B, sceneAt } from './timeline.js';
import { heroAt } from './hero.js';
import { springPose, alive, lookAt, clampPose } from './anim.js';
import { RAMPS, rgb01 } from '../../common/palette.js';

const lerp = (a, b, u) => a + (b - a) * u, cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), sm = u => { u = cl(u); return u * u * (3 - 2 * u); };
const V = (x, y, z) => new THREE.Vector3(x, y, z);
const mixPose = (a, b, u) => { const o = {}; for (const k of new Set([...Object.keys(a), ...Object.keys(b)])) { const x = a[k] ?? b[k], y = b[k] ?? a[k]; o[k] = Array.isArray(x) ? x.map((v, i) => lerp(v, y[i], u)) : lerp(x, y, u); } return o; };
const BASE = { hipsY: 0, lean: 0, twist: 0, sway: 0, head: [0, 0, 0], shR: [-0.12, 0, 0], shL: [0.12, 0, 0], elR: 0.12, elL: 0.12, wrR: [0, 0, 0], wrL: [0, 0, 0], curlR: 0.35, curlL: 0.35, thumbR: 0.2, thumbL: 0.2, thR: 0, knR: 0, thL: 0, knL: 0 };
const P = o => ({ ...BASE, ...o });
const IDLE = P({ shR: [-0.12, 0, 0.05], elR: 0.15, shL: [0.12, 0, 0.05], elL: 0.15 });
const SWORD = P({ lean: -0.08, shR: [-0.25, 0, 1.0], elR: 0.55, wrR: [0, 0, 0.2], curlR: 1.2, shL: [0.25, 0, 0.45], elL: 0.6, curlL: 0.8, thR: 0.25, knR: 0.2, thL: -0.2, knL: 0.15 });
const PHONE = P({ shR: [-0.15, 0, 1.15], elR: 0.55, wrR: [0, 0, -0.2], curlR: 1.0, shL: [0.12, 0, 0.1], elL: 0.3, head: [0, 0, -0.08] });
const DROP = P({ shR: [-0.35, 0, 0.55], elR: 2.15, wrR: [0, 0, 0.3], curlR: 1.0, head: [0, 0, 0.35], shL: [0.12, 0, 0.1], elL: 0.3 });
const FLEX = P({ shL: [0.25, 0, 1.5], elL: 1.95, curlL: 1.4, shR: [-0.12, 0, 0.1], elR: 0.3, head: [0, 0.35, 0.05], thR: 0.08, thL: -0.08 });
const START = P({ lean: -1.05, hipsY: -0.42, head: [0, 0, 0.75], thR: 1.55, knR: 1.95, thL: 0.75, knL: 0.95, shR: [-0.12, 0, -0.15], elR: 0.05, shL: [0.12, 0, -0.15], elL: 0.05, curlR: 0.1, curlL: 0.1 });
const TRIP = P({ lean: -0.65, head: [0, 0, 0.35], shR: [-0.45, 0, 1.3], elR: 0.2, shL: [0.45, 0, 1.3], elL: 0.2, thR: 0.9, knR: 0.4, thL: -0.45, knL: 0.2 });
const OUCH = P({ lean: 0.25, head: [0, 0.2, -0.15], shR: [-0.3, 0, 1.0], elR: 2.3, curlR: 0.6, shL: [0.12, 0, 0.1], elL: 0.3, thR: -0.2, thL: 0.25, knL: 0.2 });
const run = (ph, k = 1) => { const s = Math.sin(ph), c = Math.cos(ph); return P({ lean: -0.22 * k, hipsY: -0.04 * k + 0.05 * k * Math.abs(s), thR: 0.75 * s * k, knR: (0.5 + 0.6 * Math.max(0, -c)) * k, thL: -0.75 * s * k, knL: (0.5 + 0.6 * Math.max(0, c)) * k,
  shR: [-0.12, 0, -0.9 * s * k], elR: 1.1 * k, shL: [0.12, 0, 0.9 * s * k], elL: 1.1 * k, curlR: 0.9, curlL: 0.9 }); };
const walk = ph => { const s = Math.sin(ph); return P({ thR: 0.4 * s, knR: 0.25 + 0.2 * Math.max(0, -Math.cos(ph)), thL: -0.4 * s, knL: 0.25 + 0.2 * Math.max(0, Math.cos(ph)), shR: [-0.12, 0, -0.35 * s], shL: [0.12, 0, 0.35 * s], elR: 0.3, elL: 0.3 }); };
const TAU = Math.PI * 2;

export const TRACK_Z = 200, LAB_X = 100, STAIRS_X = 400;
export const EYE_C = V(300, 10, 0), VIRUS0 = V(200, 10, 0), CELL_C = V(212, 10, 0);

export class Mechanism extends BaseScene {
  constructor(canvas, T) {
    super(canvas, T);
    const s = this.scene;
    const ch = buildCharacter(HERO); this.ch = ch; s.add(ch.root); const J = ch.J;
    if (J.scarfTail) J.scarfTail.visible = false;
    this.cat = addCatEyes(J); this.gear = addHunterGear(J);
    // eyelids: skin plates hinged at the top of each eye, scaled down to close
    this.lids = []; for (const z of [-1, 1]) { const g = new THREE.Group(); g.position.set(0.0995, 0.124 + 0.021, z * 0.035); J.head.add(g);
      g.add(mesh(new THREE.PlaneGeometry(0.046, 0.044).translate(0, -0.022, 0).rotateY(Math.PI / 2), ramp('skin', { bias: -0.05, noRim: true }))); g.scale.y = 0.001; this.lids.push(g); }
    this.sword = buildSword(); this.sword.rotation.z = Math.PI; this.sword.position.set(0.0, -0.07, 0); J.handR.add(this.sword);
    this.phone = buildPhone(); this.phone.position.set(0.02, -0.08, 0); this.phone.rotation.set(0, Math.PI / 2, 0); J.handR.add(this.phone);
    this.dropper = buildDropper(); this.dropper.position.set(0.02, -0.09, 0); this.dropper.rotation.z = Math.PI; J.handR.add(this.dropper);
    this.shadow = mesh(new THREE.CircleGeometry(0.42, 20).scale(1, 1, 0.7).rotateX(-Math.PI / 2), ramp('ink', { bias: 0.03, noOutline: true }), 0, 0.02, 0); ch.root.add(this.shadow);
    this.arms = [J.shR, J.shL];
    const fr = buildCharacter(protagonist({ top: 'red', collar: 'red', scarf: null, hair: 'ink', legScale: 0.92 })); this.friend = fr; s.add(fr.root); fr.root.position.set(12, 0, -2.5); fr.root.rotation.y = Math.PI * 0.9;
    applyPose(fr.J, IDLE);
    this.forest = buildForest(); s.add(this.forest);
    this.monster = buildMonster(); this.monster.position.set(7, 0, -1.4); this.monster.rotation.y = Math.PI + 0.25; s.add(this.monster);
    this.lab = buildLab(); this.lab.root.position.set(LAB_X, 0, 0); s.add(this.lab.root);
    this.virus = buildVirus(); s.add(this.virus.root);
    this.cell = buildCell(); this.cell.root.position.copy(CELL_C); s.add(this.cell.root);
    this.eye = buildEye(); this.eye.root.position.copy(EYE_C); s.add(this.eye.root);
    this.track = buildTrack(); this.track.root.position.set(0, 0, TRACK_Z); s.add(this.track.root);
    this.stairs = buildStairs(); this.stairs.position.set(STAIRS_X, 0, 0); s.add(this.stairs);
    // anchors
    this.anchor('eyeR', J.head, [0.1, 0.1, 0.04]); this.anchor('eyeL', J.head, [0.1, 0.1, -0.04]); this.anchor('head', J.head, [0.02, 0.2, 0]); this.anchor('handR', J.handR, [0, -0.08, 0]);
    this.anchor('phoneTip', this.phone, [0, 0.07, 0]);
    this.lab.big.forEach((f, i) => this.anchor('flask' + i, f, [0, 0.1, 0]));
    this.anchor('bad', this.virus.bad); this.anchor('gene', this.virus.gene); this.anchor('nuc', this.cell.nuc, [-1.6, 1.2, 0.8]);
    this.anchor('rods', this.eye.root, [-1.55, 0.35, -0.25]); this.anchor('mirror', this.eye.root, [-1.75, -0.4, -0.35]);
    this.anchor('friend', fr.J.head, [0, 0.25, 0]); this.anchor('pedal', this.track.pedalArm, [0.05, 0.75, 0]); this.anchor('wall', this.track.wall, [0, 2.2, 1.6]);
    this.anchor('heart', this.track.heart, [0, 0.4, 0]); this.anchor('mEyeA', this.monster.userData.head, [0.42, 0.02, 0.16]); this.anchor('mEyeB', this.monster.userData.head, [0.42, 0.02, -0.16]);
    for (let i = 0; i < 4; i++) this.anchor('step' + i, this.stairs, [i * 1.6 + 0.3, 0.7 * (i + 1) - 0.1, 1.5]);
    const wp = o => { o.updateWorldMatrix(true, false); return o.getWorldPosition(V()); };
    this.X = { LAB_X, TRACK_Z, STAIRS_X, get monsterHead() { return wp(this._m); }, _m: this.monster.userData.head, get friendHead() { return wp(this._f); }, _f: fr.J.head,
      heartPos: V(-12, 2.4, TRACK_Z), flaskLook: u => { for (let i = 2; i >= 0; i--) { const t0 = 0.6 + i * 1.1; if (u > t0 - 0.2) { const f = this.lab.big[i]; return u < t0 + 1.2 ? wp(f) : V(LAB_X, 1.1, 0); } } return V(LAB_X, 1.1, 0); } };
    this.objs = { forest: this.forest, monster: this.monster, friend: fr.root, lab: this.lab.root, virus: this.virus.root, cell: this.cell.root, eye: this.eye.root, track: this.track.root, stairs: this.stairs };
  }
  get flat3d() { return !!globalThis.FLAT3D; }
  look(pos, tgt) { const d = Math.hypot(pos.x - tgt.x, pos.y - tgt.y, pos.z - tgt.z); return { tx: tgt.x, ty: tgt.y, tz: tgt.z, d, az: Math.atan2(pos.x - tgt.x, pos.z - tgt.z) * 180 / Math.PI, el: Math.asin((pos.y - tgt.y) / d) * 180 / Math.PI }; }
  virusPos(t) { const u = t - B.virus[0], k = sm((u - 4.0) / 1.4); return VIRUS0.clone().lerp(V(205.4, 10, 0.3), k); }
  shot(t) {
    const S = sceneAt(t), u = t - B[S][0], L = (p, q) => this.look(p, q);
    switch (S) {
      case 'hook': { if (u < 1.6) { const k = u / 1.6; return L(V(1.05 - 0.25 * k, 1.58, 0.55 - 0.1 * k), V(0.06, 1.5, 0)); }
        const k = sm((u - 1.45) / 0.6); return L(V(lerp(0.9, -3.9, k), lerp(1.6, 2.35, k), lerp(0.5, 1.15, k)), V(lerp(0.3, 4.0, k), lerp(1.5, 2.15, k), lerp(0, -0.75, k))); }
      case 'ask': { const x = this.heroX; return L(V(x + 0.6, 1.7, 7.5), V(x + 0.5, 1.15, 0)); }
      case 'fiction': { const a = lerp(0.35, -0.25, u / 7.2); return L(V(LAB_X + 0.3 + 9 * Math.sin(a), 3.6, 9 * Math.cos(a)), V(LAB_X + 0.5, 1.5, -0.3)); }
      case 'virus': { const vp = this.virusPos(t);
        if (u < 4.0) { const k = u / 4.0; return L(vp.clone().add(V(-6.4 + 0.6 * k, 1.6, 3.0 - 0.4 * k)), vp.clone().add(V(-0.6, 0.6, 0.4))); }
        if (u < 5.4) { const k = sm((u - 4.0) / 1.4); return L(vp.clone().add(V(lerp(-5.8, -14, k), lerp(1.6, 4.0, k), lerp(2.6, 9, k))), vp.clone().add(V(-0.6, 0.6, 0.4)).lerp(V(210.4, 10.2, -0.4), k)); }
        const k = sm((u - 5.4) / 2.6); return L(V(lerp(191.4, 193.4, k), 14.0, lerp(9, 8, k)), V(210.4, 10.2, -0.4)); }
      case 'eyeA': { const a = lerp(0.35, 0.05, u / 4.6); return L(EYE_C.clone().add(V(0.6 + 14 * Math.sin(a), 2.6, 14 * Math.cos(a))), EYE_C.clone().add(V(0.4, 0.4, 0))); }
      case 'eyeB': { const k = u / 4.4; return L(V(-3.4 + 0.4 * k, 2.0, 1.25), V(12, 1.0, -2.5)); }
      case 'muscle': { const k = sm(u / 8); return L(V(-7.15 + 0.1 * k, 1.8, TRACK_Z + 6.7 - 0.6 * k), V(-7.1, 1.5, TRACK_Z + 0.2)); }
      case 'heart': { const a = lerp(0.75, 0.35, u / 6); return L(V(-12.4 + 9 * Math.sin(a), 2.6, TRACK_Z + 0.9 + 9 * Math.cos(a)), V(-12.4, 1.5, TRACK_Z + 0.9)); }
      case 'reflex': { const hx = this.heroPX ?? 0, back = L(V(-4.3, 1.75, TRACK_Z + 0.55), V(5.2, 1.0, TRACK_Z - 0.15)), side = L(V(Math.min(hx, 3.9) - 0.6, 1.5, TRACK_Z + 5.6), V(Math.min(hx, 3.9) + (hx > 3.95 ? 0.15 : 0.6), 0.85, TRACK_Z - 0.2));
        const k = sm((u - 1.05) / 0.5); if (k <= 0) return back; if (k >= 1) return side;
        const o = {}; for (const q of ['tx', 'ty', 'tz', 'd', 'az', 'el']) o[q] = lerp(back[q], side[q], k); return o; }
      case 'ladder': { const k = u / 6; return L(V(STAIRS_X + 12.5 - 1.0 * k, 3.6, 17 - 1.0 * k), V(STAIRS_X + 2.0, 2.0, 0)); }
      case 'bill': { const k = u / 6; return L(V(LAB_X + 3.2, 2.2, 4.6 - 0.4 * k), V(LAB_X + 3.2, 1.45, -0.8)); }
      case 'loop': { const k = u / 3.2; return L(V(-3.6 + 0.3 * k, 2.0, 1.2), V(7, 2.6, -1.4)); }
      default: return L(V(3, 2, 6), V(0, 1, 0));
    }
  }
  setCamera(t, k) {
    if (k && k.__sheet) return super.setCamera(t, k);
    this.update(t);
    const o = this.shot(t);
    // reflex: a small shake when he hits the wall
    const a = t - (B.reflex[0] + 2.3); if (a > 0 && a < 0.35) { const A = 0.06 * (1 - a / 0.35); o.tx += A * Math.sin(t * 90); o.ty += A * Math.sin(t * 70); }
    if (!this.flat3d) {
      // living camera: slow handheld drift (orbit + target), plus a small kick when the hero hits the ground after the trip
      const n = (f, p) => Math.sin(t * f + p) * 0.6 + Math.sin(t * f * 2.17 + p * 1.7) * 0.4;
      o.az += 0.35 * n(0.41, 1.3); o.el += 0.22 * n(0.33, 4.1); o.tx += 0.012 * n(0.57, 2.2); o.ty += 0.01 * n(0.49, 0.7);
      const b = t - (B.ask[0] + 2.05); if (b > 0 && b < 0.3) { const A = 0.03 * (1 - b / 0.3); o.ty += A * Math.sin(t * 80); o.tx += A * 0.6 * Math.sin(t * 63); }
    }
    this._focus = [o.tx, o.ty, o.tz];
    super.setCamera(t, o);
  }
  // 3D upgrade: per-scene world light, cast shadows, point lights from glowing props, depth fog.
  lighting(t) {
    if (this.flat3d) return null;
    const S = this.scene_ ?? sceneAt(t), f = this._focus || [0, 1, 0], c = h => rgb01(h);
    const night = { dir: [-0.6, 0.6, 0.5], amb: -0.14, fog: { c: c(RAMPS.ink[2]), near: 7, far: 34, max: 0.75 } };
    const mEye = this.monster.userData.head.getWorldPosition(V()).add(V(0.5, 0, 0));
    const sh = (half, extra = {}) => ({ center: [f[0], Math.max(0, f[1] - 0.6), f[2]], half, size: 2048, ...extra });
    const hp = this.ch.root.position, heroKey = { pos: [hp.x + 0.5, hp.y + 2.3, hp.z + 0.7], i: 0.5, r: 1.7, c: c(RAMPS.bone[3]) };
    switch (S) {
      case 'hook': case 'loop': return { ...night, shadow: sh(9), points: [heroKey, { pos: mEye.toArray(), i: 0.9, r: 3.2, c: c(RAMPS.red[2]) }, ] };
      case 'ask': return { ...night, amb: -0.06, fog: { ...night.fog, near: 9, max: 0.6 }, shadow: sh(6), points: [heroKey, { pos: [this.heroX + 2.2, 0.35, 1.2], i: 0.55, r: 2.8, c: c(RAMPS.teal[3]) }] };
      case 'eyeB': return { ...night, amb: -0.12, shadow: sh(10), points: [heroKey] };
      case 'fiction': case 'bill': { const X = LAB_X; return { dir: [0.55, 0.65, 0.45], amb: -0.24, shadow: sh(S === 'bill' ? 5 : 8),
        fog: { c: c(RAMPS.ink[1]), near: 9, far: 24, max: 0.55 },
        points: [{ pos: [X, 1.5, 0], i: 0.95, r: 4.6, c: c(RAMPS.teal[3]) }, { pos: [X + 2.2, 1.35, -1.1], i: 0.75, r: 2.8, c: c(RAMPS.gold[3]) }, { pos: [X + 4.2, 1.35, -0.6], i: 0.75, r: 2.8, c: c(RAMPS.gold[3]) }] }; }
      case 'virus': case 'eyeA': return { dir: [-0.4, 0.8, 0.45] };
      case 'muscle': case 'heart': case 'reflex': return { dir: [-0.65, 0.55, 0.45], amb: -0.04, shadow: sh(S === 'heart' ? 8 : 6),
        fog: { c: c(RAMPS.ink[3]), near: 16, far: 50, max: 0.45 } };
      case 'ladder': return { dir: [-0.6, 0.6, 0.45], amb: -0.06, shadow: sh(9), fog: { c: c(RAMPS.ink[2]), near: 16, far: 40, max: 0.4 } };
      default: return null;
    }
  }
  show(list) { for (const [k, o] of Object.entries(this.objs)) o.visible = list.includes(k); }
  update(t) {
    const S = sceneAt(t), u = t - B[S][0], J = this.ch.J, R = this.ch.root;
    const vis = { hook: ['forest', 'monster'], ask: ['forest'], fiction: ['lab'], virus: ['virus', 'cell'], eyeA: ['eye'], eyeB: ['forest', 'friend'], muscle: ['track'], heart: ['track'], reflex: ['track'], ladder: ['stairs'], bill: ['lab'], watt: [], loop: ['forest', 'monster'] };
    this.show(vis[S] || []);
    const X = this.X;
    const H = heroAt(S, u, t, X);
    // target pose at scene time s, with the alive layer and the look-at; then springs smooth the whole chain
    const target = s => { const h = s === u ? H : heroAt(S, s, B[S][0] + s, X), p = alive(h.pose, B[S][0] + s, h.aliveK, h.aliveO);
      if (h.look && h.lookW > 0) { const th = h.rot, d = h.look.clone().sub(V(h.pos[0], h.pos[1] + 1.6, h.pos[2])); lookAt(p, V(d.x * Math.cos(th) - d.z * Math.sin(th), d.y, d.x * Math.sin(th) + d.z * Math.cos(th)), h.lookW); }
      return p; };
    const pose = H.on ? clampPose(springPose(target, u)) : null;
    R.visible = H.on; R.position.set(...H.pos); R.rotation.y = H.rot; this.heroPX = H.pos[0]; if (S === 'ask') this.heroX = H.x;
    if (pose) { applyPose(J, pose); J.hips.rotation.x = pose.roll || 0; }
    for (const a of this.arms) a.scale.set(0.95 * H.armK, 0.95, 0.95 * H.armK);
    for (const e of this.cat) e.scale.setScalar(Math.max(0.001, H.eyes));
    for (const l of this.lids) l.scale.y = Math.max(0.001, H.lid);
    const item = H.item;
    this.sword.visible = item === 'sword'; this.gear.backSword.visible = item !== 'sword'; this.phone.visible = item === 'phone'; this.dropper.visible = item === 'dropper';
    // lab: bubbles, flasks pour one by one (fiction) or stand on the table with prices (bill)
    const lab = this.lab; lab.bubbles.forEach((b, i) => { const a = ((t * 0.7 + i * 0.137) % 1); b.position.set(Math.cos(i * 2.3) * 0.45, 0.95 + a * 0.5, Math.sin(i * 2.3) * 0.45); b.scale.setScalar(Math.max(0.01, 1 - a)); });
    lab.big.forEach((f, i) => { f.visible = true; f.rotation.set(0, 0, 0);
      if (S === 'fiction') { const t0 = 0.6 + i * 1.1, k = sm((u - t0) / 0.5), tip = sm((u - t0 - 0.5) / 0.25), back = sm((u - t0 - 1.0) / 0.3);
        const home = V(2.6 + i * 0.6, 1.12, -0.8), top = V(0.15, 1.9, 0.1); f.position.copy(home.clone().lerp(top, k * (1 - back))); f.position.y += Math.sin(k * Math.PI) * 0.4 * (1 - back);
        f.rotation.z = 2.0 * tip * (1 - back); }
      else if (S === 'bill') f.position.set(2.85 + i * 0.35, 1.12, -0.8);
      else f.position.set(2.6 + i * 0.6, 1.12, -0.8); });
    // virus: the sick part leaves, the gene goes in, the virus travels to the cell and drops the gene in the nucleus
    if (S === 'virus') { const vz = this.virusPos(t); this.virus.root.position.copy(vz); this.virus.shell.rotation.y = 0.2 * Math.sin(t * 0.8);
      const out = sm((u - 1.0) / 1.2); this.virus.bad.position.set(-out * 2.6, out * 1.6, out * 1.2); this.virus.bad.scale.setScalar(Math.max(0.01, 1 - out * 0.6)); this.virus.bad.visible = out < 0.99;
      const inn = sm((u - 2.0) / 1.0), gp = V(-2.6 * (1 - inn), -1.2 * (1 - inn), 1.0 * (1 - inn)), dock = sm((u - 5.6) / 1.4);
      const nucW = this.cell.nuc.getWorldPosition(V()), gw = vz.clone().add(gp).lerp(nucW.clone().add(V(-1.8, 0.4, 0.6)), dock);
      this.virus.gene.position.copy(gw.sub(vz)); this.virus.gene.visible = u > 1.8 && u < 7.4; this.virus.gene.rotation.set(t * 0.7, t, 0);
      const fl = sm((u - 6.6) / 0.3) * (1 - sm((u - 7.4) / 0.6)); this.cell.nuc.scale.setScalar(1 + 0.08 * fl * Math.sin(t * 20 + 1)); }
    else { this.virus.root.position.copy(VIRUS0); }
    // track props
    const tr = this.track; tr.pedalArm.rotation.z = S === 'muscle' ? lerp(-0.55, 0.45, sm((u - 3.0) / 0.35)) : -0.55;
    const bpm = S === 'heart' ? (u < 2 ? 70 : u < 4 ? 40 : 27) : 60; this.bpm = bpm;
    const ph = ((t * bpm / 60) % 1), beat = ph < 0.12 ? Math.sin(ph / 0.12 * Math.PI) : 0; tr.heart.scale.setScalar(1 + 0.12 * beat); tr.heart.rotation.y = 0.4 + 0.15 * Math.sin(t * 0.5);
    tr.heart.visible = S === 'heart'; tr.pedal.visible = S === 'muscle'; tr.wall.visible = S === 'reflex'; tr.blocks.visible = S === 'reflex';
    // monster: sways, leans in when the light hits it
    this.monster.rotation.z = 0.03 * Math.sin(t * 1.3); this.monster.userData.head.rotation.y = 0.15 * Math.sin(t * 0.9);
    this.shadow.visible = !!this.flat3d;
    this.scene_ = S; this.u_ = u;
    return {};
  }
}
