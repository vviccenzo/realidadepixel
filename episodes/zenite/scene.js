import { THREE, ramp } from '../../common/materials.js';
import { BaseScene } from '../../common/scenebase.js';
import { buildCharacter, applyPose } from '../../common/character.js';
import { mesh, extrude, roundRect, taperTube } from '../../common/geom.js';
import { smooth, easeOutBack } from '../../common/core.js';
import { FIGHTER, buildCore, buildEmitter } from './models.js';
import { buildTarget } from '../raio/models.js';
import { PLATE_X, BEAM_FICTION, BEAM_REAL, REAL_FROM, REV } from './timeline.js';

const lerp = (a, b, u) => a + (b - a) * u;
const mixPose = (a, b, u) => { const o = {}; for (const k of new Set([...Object.keys(a), ...Object.keys(b)])) { const x = a[k] ?? b[k], y = b[k] ?? a[k]; o[k] = Array.isArray(x) ? x.map((v, i) => lerp(v, y[i], u)) : lerp(x, y, u); } return o; };
const IDLE = { shR: [-0.12, 0, 0.05], elR: 0.15, shL: [0.12, 0, 0.05], elL: 0.15, curlR: 0.25, curlL: 0.25, wrR: [0, 0, 0], wrL: [0, 0, 0], thR: 0.04, thL: -0.04 };
const WIND = { hipsY: -0.05, shR: [-0.25, 0, -0.45], elR: 1.6, wrR: [0, 0, 0.3], curlR: 0.7, thR: 0.15, knR: 0.25, thL: -0.08, knL: 0.18, lean: 0.08, shL: [0.3, 0, 0.2], elL: 0.4, twist: 0.25 };
const FIRE = { hipsY: -0.04, shR: [Math.PI, 0, Math.PI / 2], elR: 0.0, wrR: [0, 0, -(Math.PI / 2 - 0.1)], curlR: 0.08, thumbR: 0.1, thR: 0.22, knR: 0.16, thL: -0.16, knL: 0.1, lean: -0.05, shL: [0.35, 0, -0.2], elL: 0.9 };
const GUARD = { hipsY: -0.03, shR: [-0.1, 0, 0.1], elR: 0.4, shL: [0.1, 0, 0.1], elL: 0.4, curlR: 0.9, curlL: 0.9, thR: 0.06, thL: -0.06, knR: 0.05, knL: 0.05, head: [0, 0, -0.15] };

export class Mechanism extends BaseScene {
  constructor(canvas, T) {
    super(canvas, T);
    const s = this.scene;
    const ch = buildCharacter(FIGHTER); this.ch = ch; s.add(ch.root);
    this.makeShell(ch.root);
    const core = buildCore(); core.position.set(0.03, 0.33, 0); core.rotation.z = -Math.PI / 2; ch.J.spine.add(core); this.core = core;
    const em = buildEmitter(); ch.J.handR.add(em); this.em = em;
    // cables run joint by joint: chest -> shoulder -> elbow -> wrist
    const cab = (parent, pts) => ['red', 'gold', 'ink'].forEach((c, i) => parent.add(mesh(taperTube(pts.map(p => [p[0] + i * 0.006, p[1], p[2] - i * 0.005]), 0.0035, 16, 5), ramp(c))));
    this.cables = new THREE.Group();
    cab(ch.J.spine, [[0.1, 0.42, 0.06], [0.06, 0.45, 0.12], [0.02, 0.45, 0.17]]);
    cab(ch.J.shR, [[0.01, 0.0, 0.0], [0.035, -0.15, 0.0], [0.03, -0.29, 0.0]]);
    cab(ch.J.elR, [[0.03, 0.0, 0.0], [0.035, -0.13, 0.0], [0.028, -0.26, 0.0]]);
    const tg = buildTarget(); tg.position.set(PLATE_X, 0, 0.175); s.add(tg); this.targetObj = tg;
    s.add(mesh(extrude(roundRect(4.4, 1.6, 0.1), 0.02, 0.004).rotateX(Math.PI / 2), ramp('ink', { ghost: 0.35, noRim: true, noOutline: true }), 1.2, -0.012, 0.1));
    for (const [x, z, r] of [[0.07, 0.092, 0.13], [0.07, -0.092, 0.13], [PLATE_X + 0.03, 0.175, 0.25]]) s.add(mesh(new THREE.CircleGeometry(r, 16).rotateX(-Math.PI / 2), ramp('ink', { ghost: 0.5, noRim: true, noOutline: true }), x, 0.002, z));
    for (const src of [core.userData.anchors, em.userData.anchors, tg.userData.anchors]) Object.assign(this.anchors, src);
    this.anchor('palm', ch.J.handR, [0.03, -0.05, 0]);
    this.anchor('coreFront', ch.J.spine, [0.13, 0.33, 0.0]);
    this.anchor('cableSh', ch.J.shR, [0.035, -0.05, 0]); this.anchor('cableArm', ch.J.shR, [0.04, -0.2, 0]); this.anchor('cableWr', ch.J.elR, [0.032, -0.22, 0]);
    this.anchor('beamMid', s, [(0.8 + PLATE_X) / 2, 1.42, 0.175]);
    this.sheets = {
      lutadora: () => { const c = buildCharacter(FIGHTER); applyPose(c.J, FIRE); return c.root; },
      nucleo: () => { const g = buildCore(); g.userData.rot.fic.visible = false; return g; },
      emissor: () => buildEmitter(),
    };
  }
  poseAt(t, pt) {
    const breathe = 0.012 * Math.sin(pt * Math.PI * 2 / 3.4), sway = 0.008 * Math.sin(pt * Math.PI * 2 / 5.1);
    let p;
    if (t < 1.5) p = GUARD;
    else if (t < 2.6) p = mixPose(GUARD, WIND, smooth((t - 1.5) / 1.1));
    else if (t < 3.5) p = mixPose(WIND, FIRE, easeOutBack((t - 2.6) / 0.9));
    else if (t < 7.5) p = { ...FIRE, lean: FIRE.lean - 0.025 * Math.sin((t - 3.5) * 9) * Math.exp(-(t - 3.5) * 2) };
    else if (t < 8.5) p = mixPose(FIRE, IDLE, smooth(t - 7.5));
    else if (t < 19.5) p = IDLE;
    else if (t < 20.5) p = mixPose(IDLE, FIRE, smooth(t - 19.5));
    else if (t < 31) p = { ...FIRE };
    else if (t < 32) p = mixPose(FIRE, IDLE, smooth(t - 31));
    else p = IDLE;
    p = { ...p, breathe, sway };
    // the gyroscope fights the torso twist (chapter 4): the twist lags and wobbles
    if (t >= 25 && t < 30) { const u = (t - 25) / 5; p.twist = (p.twist || 0) + 0.35 * Math.sin(u * Math.PI * 2) * Math.sin(u * Math.PI); p.lean2 = 0.06 * Math.sin(u * Math.PI * 4) * Math.sin(u * Math.PI); }
    return p;
  }
  update(t) {
    const T = this.T, pt = T.procTime(t);
    applyPose(this.ch.J, this.poseAt(t, pt));
    this.setShell(T.shellAt(t));
    const R = this.core.userData.rot;
    R.rotor.rotation.y = pt * Math.PI * 2 * REV;       // flywheel angle from process time
    R.fic.visible = t < REAL_FROM;
    R.fic.rotation.x = t * 3; R.fic.rotation.y = t * 2.2;
    this.em.visible = t >= REAL_FROM;
    let h = 0;
    for (const [a, b] of [BEAM_FICTION, BEAM_REAL]) { if (t < a) break; h = Math.min(1, h + (Math.min(t, b) - a) * 0.7); if (t > b) h *= Math.exp(-(t - b) * 1.5); }
    const hot = this.anchors.hotGroup; hot.visible = h > 0.03; hot.scale.setScalar(0.3 + h);
    return {};
  }
}
