import { THREE, ramp, setGhost } from '../../common/materials.js';
import { BaseScene } from '../../common/scenebase.js';
import { buildCharacter, applyPose } from '../../common/character.js';
import { mesh, lathe, extrude, roundRect } from '../../common/geom.js';
import { smooth, clamp, easeOutBack } from '../../common/core.js';
import { HERO, buildTorsoOrgans, buildArmAnatomy, buildMicro, buildGauntlet, buildTarget } from './models.js';
import { PLATE_X, BEAM_FICTION, BEAM_REAL, GAUNTLET_FROM, MICRO_POS } from './timeline.js';

const lerp = (a, b, u) => a + (b - a) * u;
const mixPose = (a, b, u) => { const o = {}; for (const k of new Set([...Object.keys(a), ...Object.keys(b)])) { const x = a[k] ?? b[k], y = b[k] ?? a[k]; o[k] = Array.isArray(x) ? x.map((v, i) => lerp(v, y[i], u)) : lerp(x, y, u); } return o; };

// poses
const IDLE = { shR: [-0.12, 0, 0.05], elR: 0.15, shL: [0.12, 0, 0.05], elL: 0.15, curlR: 0.25, curlL: 0.25, wrR: [0, 0, 0], wrL: [0, 0, 0] };
const WIND = { hipsY: -0.04, shR: [-0.25, 0, -0.45], elR: 1.6, wrR: [0, 0, 0.3], curlR: 0.7, thR: 0.12, knR: 0.22, thL: -0.05, knL: 0.15, lean: 0.06, shL: [0.3, 0, 0.2], elL: 0.4 };
const FIRE = { hipsY: -0.03, shR: [Math.PI, 0, Math.PI / 2], elR: 0.0, wrR: [0, 0, -(Math.PI / 2 - 0.1)], curlR: 0.08, thumbR: 0.1, thR: 0.18, knR: 0.12, thL: -0.12, knL: 0.08, lean: -0.05, shL: [0.35, 0, -0.2], elL: 0.9 };
const GRIP = { hipsY: -0.02, shR: [Math.PI / 2, 0, Math.PI / 2], elR: 0.0, wrR: [0, 0, 0.0], curlR: 1.35, thumbR: 0.9, thR: 0.1, knR: 0.08, thL: -0.08, knL: 0.06, lean: -0.03, shL: [0.3, 0, 0.15], elL: 0.6 };
const TIRED = { hipsY: -0.035, shR: [Math.PI / 2 - 0.2, 0, 0.35], elR: 0.5, wrR: [0, 0, 0], curlR: 1.2, thumbR: 0.8, shL: [0.15, 0, 0.0], elL: 0.25, head: [0, 0, -0.25], lean: 0.08, knR: 0.08, knL: 0.08 };

export class Mechanism extends BaseScene {
  constructor(canvas, T) {
    super(canvas, T);
    const s = this.scene;
    const ch = buildCharacter(HERO); this.ch = ch; s.add(ch.root);
    this.makeShell(ch.root);
    // internals (added after the shell so they are not part of it)
    const org = buildTorsoOrgans(); ch.J.spine.add(org); this.org = org;
    const arm = buildArmAnatomy(); ch.J.shR.add(arm.up); ch.J.elR.add(arm.fore); this.arm = arm;
    const gl = buildGauntlet(); ch.J.elR.add(gl); this.gl = gl;
    const tg = buildTarget(); tg.position.set(PLATE_X, 0, 0.175); s.add(tg); this.targetObj = tg;
    const mi = buildMicro(); mi.position.set(...MICRO_POS); s.add(mi); this.micro = mi;
    s.add(mesh(extrude(roundRect(4.4, 1.6, 0.1), 0.02, 0.004).rotateX(Math.PI / 2), ramp('ink', { ghost: 0.35, noRim: true, noOutline: true }), 1.2, -0.012, 0.1));
    // contact shadows (dithered) under feet and stand
    for (const [x, z, r] of [[0.07, 0.092, 0.13], [0.07, -0.092, 0.13], [PLATE_X + 0.03, 0.175, 0.25]]) s.add(mesh(new THREE.CircleGeometry(r, 16).rotateX(-Math.PI / 2), ramp('ink', { ghost: 0.5, noRim: true, noOutline: true }), x, 0.002, z));
    for (const src of [org.userData.anchors, arm.A, gl.userData.anchors, tg.userData.anchors, mi.userData.anchors]) Object.assign(this.anchors, src);
    this.anchor('palm', ch.J.handR, [0.03, -0.05, 0]);
    this.anchor('beamMid', s, [(0.75 + PLATE_X) / 2, 1.42, 0.175]);
    this.anchor('beamMidR', s, [(0.9 + PLATE_X) / 2, 1.42, 0.175]);
    this.sheets = {
      personagem: () => { const c = buildCharacter(HERO); applyPose(c.J, FIRE); c.root.userData.parts = c.root.userData.parts; return c.root; },
      braco: () => { const a = buildArmAnatomy(); const g = new THREE.Group(); g.add(a.up); a.fore.position.y = -0.29; g.add(a.fore); return g; },
      mitocondria: () => buildMicro(),
      luva: () => buildGauntlet(),
      alvo: () => buildTarget(),
      orgaos: () => buildTorsoOrgans(),
    };
  }
  poseAt(t, pt) {
    const breathe = 0.012 * Math.sin(pt * Math.PI * 2 / 3.6), sway = 0.008 * Math.sin(pt * Math.PI * 2 / 5.3);
    let p;
    if (t < 1.5) p = IDLE;
    else if (t < 2.6) p = mixPose(IDLE, WIND, smooth((t - 1.5) / 1.1));                 // anticipation
    else if (t < 3.5) p = mixPose(WIND, FIRE, easeOutBack((t - 2.6) / 0.9));            // thrust with overshoot
    else if (t < 7.5) p = { ...FIRE, lean: FIRE.lean - 0.02 * Math.sin((t - 3.5) * 9) * Math.exp(-(t - 3.5) * 2) };
    else if (t < 8.5) p = mixPose(FIRE, IDLE, smooth(t - 7.5));
    else if (t < 15) p = IDLE;
    else if (t < 16) p = mixPose(IDLE, GRIP, smooth(t - 15));
    else if (t < 31) p = GRIP;
    else if (t < 32) p = mixPose(GRIP, TIRED, smooth(t - 31));
    else if (t < 38) p = TIRED;
    else p = mixPose(TIRED, IDLE, smooth((t - 38) / 1.2));
    p = { ...p, breathe, sway };
    // squeezing the grip (reality): fingers pump; rate follows the speed track
    if (t >= 16 && t < 31) p.curlR = GRIP.curlR + 0.12 * Math.sin(pt * Math.PI * 2 * 2);
    return p;
  }
  update(t) {
    const T = this.T, pt = T.procTime(t);
    applyPose(this.ch.J, this.poseAt(t, pt));
    this.setShell(T.shellAt(t));
    this.gl.visible = t >= GAUNTLET_FROM;
    // generator train turns with the squeeze (process time)
    const R = this.gl.userData.rot, w = pt * Math.PI * 2 * 3;   // 3 rev/s grip gear
    R.g1.rotation.y = w; R.g2.rotation.y = -w * 2.4; R.g3.rotation.y = -w * 2.4; R.rotor.rotation.y = -w * 2.4 * 4;
    R.lever.rotation.z = 0.08 * Math.sin(pt * Math.PI * 2 * 2);
    // fibres thicken as they contract
    const c = t >= 16 && t < 31 ? 1 + 0.08 * Math.max(0, Math.sin(pt * Math.PI * 2 * 2)) : 1;
    this.arm.A.bicepsGroup.scale.set(c, 1, c); this.arm.A.flexGroup.scale.set(c, 1, c);
    // plate heats while a beam is on
    let h = 0;
    for (const [a, b] of [BEAM_FICTION, BEAM_REAL]) { if (t < a) break; h = Math.min(1, h + (Math.min(t, b) - a) * 0.7); if (t > b) h *= Math.exp(-(t - b) * 1.5); }
    const hot = this.anchors.hotGroup; hot.visible = h > 0.03; hot.scale.setScalar(0.3 + h);
    return { heat: h };
  }
}
