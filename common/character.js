// Original articulated character (rigged hierarchy of joints). Faces +x, feet at y = 0.
import { THREE, ramp } from './materials.js';
import { mesh, lathe, limbProfile, taperTube, extrude, roundRect, V3 } from './geom.js';

const G = () => new THREE.Group();
const at = (parent, x, y, z) => { const g = G(); g.position.set(x, y, z); parent.add(g); return g; };

export function buildCharacter(style) {
  const S = style, M = {};
  const mat = (k, o) => (M[k + JSON.stringify(o || {})] ||= ramp(S[k] || k, o));
  const skin = () => mat('skin'), top = () => mat('top'), bottom = () => mat('bottom');
  const J = {};          // joints
  const root = G(); J.root = root;
  const hips = at(root, 0, 0.95, 0); J.hips = hips;
  const spine = at(hips, 0, 0.04, 0); J.spine = spine;

  // ---- pelvis / trousers top, belt, buckle, pockets, fly seam ----
  hips.add(mesh(lathe([[0.135, 0.07], [0.15, 0.0], [0.158, -0.07], [0.14, -0.13], [0.0, -0.15]], 18, 0.8, 1.12), bottom()));
  hips.add(mesh(taperTube(Array.from({ length: 25 }, (_, i) => { const a = i / 24 * Math.PI * 2; return [Math.cos(a) * 0.118, 0.05, Math.sin(a) * 0.168]; }), 0.016, 48, 5, true), mat('belt')));
  hips.add(mesh(extrude(roundRect(0.05, 0.035, 0.006), 0.012, 0.002).rotateY(Math.PI / 2), mat('buckle'), 0.12, 0.05, 0));
  for (const z of [-1, 1]) hips.add(mesh(extrude([[0, 0], [0.06, 0], [0.05, -0.045], [0.0, -0.035]], 0.006, 0.002).rotateY(Math.PI / 2), bottom(), 0.115, 0.0, z * 0.085));
  hips.add(mesh(taperTube([[0.124, 0.03, 0], [0.13, -0.04, 0.0], [0.12, -0.1, 0]], 0.004, 8, 4), mat('bottom', { bias: -0.2 })));

  // ---- torso (shirt / suit) with folds, collar, hem ----
  const torsoProf = [[0.135, 0.0], [0.142, 0.06], [0.138, 0.14], [0.15, 0.22], [0.168, 0.31], [0.172, 0.38], [0.158, 0.44], [0.1, 0.49], [0.05, 0.505]];
  const torso = mesh(lathe(torsoProf, 20, 0.74, 1.16), top()); spine.add(torso); J.torso = torso;
  spine.add(mesh(taperTube(Array.from({ length: 25 }, (_, i) => { const a = i / 24 * Math.PI * 2; return [Math.cos(a) * 0.105, 0.005, Math.sin(a) * 0.162]; }), 0.01, 48, 5, true), mat('top', { bias: -0.15 })));
  if (!S.cleanShirt) for (const [y, amp, ph] of [[0.1, 0.006, 0], [0.16, 0.005, 1.3], [0.27, 0.004, 2.1]]) {   // cloth folds across the belly/chest front
    spine.add(mesh(taperTube(Array.from({ length: 9 }, (_, i) => { const a = -0.7 + i / 8 * 1.4; return [Math.cos(a) * 0.112 * (1 + (y > 0.2 ? 0.15 : 0)), y + Math.sin(a * 3 + ph) * amp, Math.sin(a) * 0.15]; }), u => 0.006 * Math.sin(Math.PI * u), 16, 4), mat('top', { bias: -0.2 })));
  }
  spine.add(mesh(taperTube(Array.from({ length: 21 }, (_, i) => { const a = i / 20 * Math.PI * 2; return [Math.cos(a) * 0.058, 0.49 + (Math.cos(a) > 0 ? -0.01 * Math.cos(a) : 0), Math.sin(a) * 0.068]; }), 0.012, 40, 5, true), mat('collar')));
  if (S.chestDetail) S.chestDetail(spine, mat);
  const MU = 1 + (S.muscle || 0);
  if (S.muscle) spine.add(mesh(new THREE.SphereGeometry(0.1, 14, 10).scale(0.36, 0.42, 1.5), top(), 0.098, 0.355, 0));   // broad chest under the shirt
  if (S.tank) for (const z of [-1, 1]) spine.add(mesh(taperTube([[0.1, 0.4, z * 0.085], [0.04, 0.495, z * 0.105], [-0.04, 0.495, z * 0.105], [-0.1, 0.4, z * 0.085]], 0.012, 12, 5), mat('top', { bias: -0.1 })));

  // ---- neck & head ----
  const neck = at(spine, 0, 0.49, 0); J.neck = neck;
  neck.add(mesh(lathe(limbProfile(0.09, [0.048, 0.044, 0.046]), 12).rotateX(Math.PI), skin()));
  const head = at(neck, 0.005, S.headY ?? 0.085, 0); J.head = head;
  head.scale.setScalar(S.headScale || 1.08);
  const EK = S.eyeK || 1;
  head.add(mesh(lathe([[0.0, -0.005], [0.03, -0.002], [0.055, 0.02], [0.078, 0.055], [0.092, 0.1], [0.094, 0.14], [0.084, 0.185], [0.055, 0.214], [0.0, 0.226]], 20, 1.08, 0.9), skin()));
  if (S.faceFn) S.faceFn(head, mat); else {
  head.add(mesh(lathe([[0.0, 0.0], [0.022, 0.006], [0.03, 0.02], [0.0, 0.03]], 10, 1.0, 1.6), skin(), 0.05, 0.0, 0));             // chin
  head.add(mesh(lathe([[0.0, 0], [0.013, 0.003], [0.01, 0.018], [0.0, 0.021]], 8).rotateZ(-Math.PI / 2), mat('skin', { bias: 0.1 }), 0.09, 0.1, 0)); // nose
  for (const z of [-1, 1]) {
    head.add(mesh(extrude([[0, 0], [0.022, 0.01], [0.028, 0.035], [0.018, 0.055], [0.004, 0.05], [0.012, 0.03], [0.004, 0.012]], 0.01, 0.003), skin(), -0.02, 0.085, z * 0.088).rotateY(z > 0 ? 0 : Math.PI)); // ears
    const ey = EK > 1 ? 0.118 : 0.124, ez = z * 0.035 * (EK > 1 ? 1.12 : 1);
    head.add(mesh(new THREE.SphereGeometry(0.017 * EK, 10, 8).scale(0.55, 0.85, 1), mat('eyeW', { noRim: true }), 0.082 + (EK - 1) * 0.004, ey, ez));       // sclera
    head.add(mesh(new THREE.CircleGeometry(0.0095 * EK, 10).rotateY(Math.PI / 2), mat('iris', { noRim: true }), 0.0915 + (EK - 1) * 0.006, ey - 0.001, ez));
    head.add(mesh(new THREE.CircleGeometry(0.0048 * EK, 8).rotateY(Math.PI / 2), mat('ink', { noRim: true, emit: false }), 0.0925 + (EK - 1) * 0.006, ey - 0.001, ez));
    if (EK > 1) head.add(mesh(new THREE.CircleGeometry(0.0034 * EK, 6).rotateY(Math.PI / 2), mat('bone', { noRim: true, bias: 0.5 }), 0.0935 + (EK - 1) * 0.006, ey + 0.006 * EK, ez + z * 0.004));   // catchlight
    head.add(mesh(taperTube([[0.088, ey + 0.02 * EK, z * 0.018], [0.091 + (EK - 1) * 0.004, ey + 0.026 * EK, ez], [0.088, ey + 0.022 * EK, z * 0.055]], u => 0.006 * (1 - u * 0.4), 6, 4), mat('hair')));   // brows
  }
  head.add(mesh(taperTube([[0.082, 0.062, -0.02], [0.087, 0.058, 0], [0.082, 0.062, 0.02]], 0.004, 8, 4), mat('mouth', { noRim: true })));
  }
  if (S.scarf) { neck.add(mesh(new THREE.TorusGeometry(0.058, 0.026, 8, 18).rotateX(Math.PI / 2).scale(1, 1.1, 1.08), mat(S.scarf), 0.0, 0.01, 0)); J.scarfTail = at(neck, -0.05, 0.005, -0.03); J.scarfTail.add(mesh(taperTube([[0, 0, 0], [-0.08, -0.06, -0.02], [-0.16, -0.16, -0.05], [-0.2, -0.28, -0.04]], u => 0.026 * (1 - u * 0.35), 16, 6), mat(S.scarf, { bias: -0.1 }))); J.scarfTail.add(mesh(taperTube([[0, 0, 0.02], [-0.06, -0.08, 0.04], [-0.1, -0.2, 0.06]], u => 0.022 * (1 - u * 0.4), 12, 6), mat(S.scarf, { bias: 0.08 }))); }
  if (S.stubble) head.add(mesh(lathe([[0.034, 0.0], [0.058, 0.02], [0.081, 0.054], [0.093, 0.09]], 18, 1.085, 0.905, Math.PI / 2 - 1.15, 2.3), mat(S.stubble)));
  S.hairFn(head, mat);
  J.headMeshes = head;

  // ---- arms ----
  for (const side of [1, -1]) {        // +1 = right (z+), -1 = left
    const k = side > 0 ? 'R' : 'L';
    const sh = at(spine, 0.0, 0.43, side * 0.175); J['sh' + k] = sh; if (S.armScale) sh.scale.setScalar(S.armScale);
    if (!S.tank) {
      sh.add(mesh(lathe(limbProfile(0.12, [0.06, 0.058, 0.055]), 14), top()));                      // sleeve
      sh.add(mesh(taperTube(Array.from({ length: 17 }, (_, i) => { const a = i / 16 * Math.PI * 2; return [Math.cos(a) * 0.057, -0.12, Math.sin(a) * 0.057]; }), 0.008, 32, 4, true), mat('top', { bias: -0.15 })));
      sh.add(mesh(taperTube([[0.05, -0.02, side * 0.03], [0.058, -0.06, side * 0.01], [0.052, -0.1, side * 0.025]], u => 0.005 * Math.sin(Math.PI * u), 10, 4), mat('top', { bias: -0.2 }))); // sleeve fold
    } else sh.add(mesh(new THREE.SphereGeometry(0.06 * MU, 12, 9).scale(1, 1.15, 1), skin(), 0, -0.03, 0));   // deltoid
    sh.add(mesh(lathe(limbProfile(0.29, [0.048, 0.052, 0.049, 0.042, 0.038].map(r => r * MU)), 12), S.longSleeve ? top() : skin()));
    if (S.muscle && !S.longSleeve) { sh.add(mesh(new THREE.SphereGeometry(0.04 * MU, 10, 8).scale(0.75, 1.7, 0.85), skin(), 0.024, -0.15, 0)); sh.add(mesh(new THREE.SphereGeometry(0.04 * MU, 10, 8).scale(0.7, 1.8, 0.85), mat('skin', { bias: -0.08 }), -0.024, -0.14, 0)); }
    sh.add(mesh(taperTube([[0.03, -0.27, -0.02], [0.038, -0.285, 0], [0.03, -0.27, 0.02]], 0.004, 6, 3), mat(S.longSleeve ? 'top' : 'skin', { bias: -0.25 })));   // elbow crease
    const el = at(sh, 0, -0.29, 0); J['el' + k] = el;
    el.add(mesh(lathe(limbProfile(0.26, [0.04, 0.044, 0.038, 0.03, 0.027].map((r, i) => r * (i < 3 ? MU : 1))), 12), S.longSleeve ? top() : skin()));
    if (S.muscle && !S.longSleeve) el.add(mesh(new THREE.SphereGeometry(0.036 * MU, 10, 8).scale(0.9, 1.9, 0.9), skin(), 0.012, -0.075, 0));
    if (S.wraps) { el.add(mesh(lathe([[0.03, -0.19], [0.033, -0.2], [0.032, -0.258], [0.028, -0.263]], 12), mat(S.wraps))); for (let i = 0; i < 4; i++) el.add(mesh(taperTube(Array.from({ length: 9 }, (_, j) => { const a = j / 8 * Math.PI * 2; return [Math.cos(a) * 0.0335, -0.2 - i * 0.015 - Math.sin(a) * 0.006, Math.sin(a) * 0.0335]; }), 0.0018, 16, 3, true), mat(S.wraps, { bias: -0.15 }))); }
    el.add(mesh(taperTube([[-0.03, -0.235, -0.02], [-0.034, -0.245, 0], [-0.03, -0.235, 0.02]], 0.003, 6, 3), mat(S.longSleeve ? 'top' : 'skin', { bias: -0.2 })));
    if (S.cuff) el.add(mesh(lathe([[0.034, -0.2], [0.036, -0.2], [0.036, -0.25], [0.03, -0.25]], 12), mat('cuff')));
    const wr = at(el, 0, -0.26, 0); J['wr' + k] = wr;
    buildHand(wr, side, skin, mat, J, k, S);
  }
  // ---- legs ----
  for (const side of [1, -1]) {
    const k = side > 0 ? 'R' : 'L';
    const th = at(hips, 0, -0.06, side * 0.092); J['th' + k] = th; if (S.legScale) th.scale.setScalar(S.legScale);
    th.add(mesh(lathe(limbProfile(0.44, [0.085, 0.078, 0.066, 0.058]), 14), bottom()));
    th.add(mesh(taperTube([[0.02, -0.15, side * 0.06], [0.07, -0.2, side * 0.02], [0.06, -0.26, -side * 0.03]], u => 0.006 * Math.sin(Math.PI * u), 10, 4), mat('bottom', { bias: -0.2 })));
    if (S.stripe) th.add(mesh(taperTube([[0, -0.03, side * 0.083], [0, -0.22, side * 0.074], [0, -0.43, side * 0.059]], 0.008, 10, 4), mat(S.stripe)));
    const kn = at(th, 0, -0.44, 0); J['kn' + k] = kn;
    if (S.stripe) kn.add(mesh(taperTube([[0, -0.01, side * 0.059], [0, -0.2, side * 0.055], [0, -0.37, side * 0.047]], 0.007, 10, 4), mat(S.stripe)));
    kn.add(mesh(lathe(limbProfile(0.42, [0.058, 0.056, 0.048, 0.045]), 14), bottom()));
    kn.add(mesh(taperTube(Array.from({ length: 9 }, (_, i) => { const a = -0.9 + i / 8 * 1.8; return [Math.cos(a) * 0.058, -0.04 + Math.sin(a * 2) * 0.006, Math.sin(a) * 0.058]; }), u => 0.006 * Math.sin(Math.PI * u), 16, 4), mat('bottom', { bias: -0.2 })));
    kn.add(mesh(taperTube(Array.from({ length: 17 }, (_, i) => { const a = i / 16 * Math.PI * 2; return [Math.cos(a) * 0.05, -0.38, Math.sin(a) * 0.05]; }), 0.008, 32, 4, true), mat('bottom', { bias: -0.15 })));
    const an = at(kn, 0, -0.42, 0); J['an' + k] = an;
    buildShoe(an, mat, S);
  }
  J.hipH = 0.95 * (S.legScale || 1) + (S.legScale ? 0.035 * (1 - S.legScale) : 0);
  // part count (for the approval sheet)
  let parts = 0; root.traverse(o => { if (o.isMesh) parts++; });
  root.userData.parts = parts;
  return { root, J };
}

function buildHand(wr, side, skin, mat, J, k, S) {
  const hand = G(); wr.add(hand); J['hand' + k] = hand;
  const gl = S.gloves ? mat('glove') : skin();
  // palm: extruded rounded plate in the y-z plane, thickness along x
  if (S.cartoonHands) hand.add(mesh(new THREE.SphereGeometry(0.05, 14, 10).scale(0.42, 1.0, 0.95), gl, 0, -0.052, 0));   // soft round palm
  else hand.add(mesh(extrude(roundRect(0.085, 0.095, 0.02), 0.03, 0.006).rotateY(Math.PI / 2), gl, 0, -0.05, 0));
  if (S.wraps) { hand.add(mesh(extrude(roundRect(0.09, 0.045, 0.012), 0.034, 0.004).rotateY(Math.PI / 2), mat(S.wraps), 0, -0.075, 0)); hand.add(mesh(lathe([[0.031, 0.005], [0.035, -0.01], [0.033, -0.03], [0.03, -0.035]], 10, 0.75, 1.2), mat(S.wraps), 0, 0, 0)); }
  hand.add(mesh(lathe([[0.03, 0], [0.034, -0.02], [0.03, -0.04], [0.0, -0.045]], 10, 0.7, 1.2), gl, 0, 0.0, 0));            // wrist/heel of hand
  if (!S.cartoonHands) for (let i = 0; i < 4; i++) hand.add(mesh(lathe([[0, -0.006], [0.008, -0.002], [0.008, 0.002], [0, 0.006]], 8).rotateX(Math.PI / 2), mat(S.gloves ? 'glove' : 'skin', { bias: 0.1 }), -0.016, -0.094, side * (-0.03 + i * 0.02)));
  const fingers = [];
  const spec = [[-0.03, 0.068], [-0.01, 0.078], [0.01, 0.074], [0.03, 0.06]];
  spec.forEach(([z0, len], i) => {
    let parent = at(hand, 0, -0.096, side * z0);
    const segs = [];
    [0.42, 0.33, 0.25].forEach((f, j) => {
      const l = len * f * (S.cartoonHands ? 0.85 : 1), r = (0.0095 - j * 0.0012) * (S.cartoonHands ? 1.3 : 1);
      parent.add(mesh(lathe([[0, 0.002], [r, -0.002], [r * 0.95, -l * 0.5], [r * 0.9, -l + 0.002], [0, -l - 0.001]], 8), gl));
      if (j === 2 && !S.gloves && !S.cartoonHands) parent.add(mesh(new THREE.BoxGeometry(0.004, l * 0.55, r * 1.4), mat('nail', { noRim: true }), -r * 0.75, -l * 0.55, 0));
      const next = at(parent, 0, -l, 0); segs.push(parent); parent = next;
    });
    fingers.push(segs);
  });
  // thumb: 3 segments starting at the side of the palm
  let tp = at(hand, 0.012, -0.03, side * 0.045); tp.rotation.set(side * 0.6, 0, 0);
  const thumb = [];
  [0.035, 0.03, 0.025].forEach((l, j) => {
    const r = 0.011 - j * 0.0012;
    tp.add(mesh(lathe([[0, 0.002], [r, -0.002], [r * 0.95, -l * 0.5], [r * 0.9, -l + 0.002], [0, -l - 0.001]], 8), gl));
    const n = at(tp, 0, -l, 0); thumb.push(tp); tp = n;
  });
  J['fingers' + k] = fingers; J['thumb' + k] = thumb;
}

function buildShoe(an, mat, S) {
  // sole: footprint outline extruded (x forward), upper: side profile extruded, laces, toe cap, heel counter
  const foot = [[-0.05, -0.04], [0.06, -0.047], [0.16, -0.042], [0.2, -0.02], [0.205, 0.01], [0.17, 0.042], [0.06, 0.046], [-0.05, 0.04], [-0.065, 0.0]];
  an.add(mesh(extrude(foot, 0.022, 0.004).rotateX(Math.PI / 2), mat('sole'), 0, -0.068, 0));
  an.add(mesh(extrude([[-0.06, 0], [0.19, 0], [0.18, 0.03], [0.1, 0.05], [0.04, 0.085], [-0.05, 0.09], [-0.065, 0.04]], 0.084, 0.008), mat('shoe'), 0, -0.058, 0));
  an.add(mesh(extrude([[0.13, 0], [0.19, 0], [0.18, 0.03], [0.13, 0.042]], 0.088, 0.004), mat('shoe', { bias: 0.12 }), 0, -0.058, 0));   // toe cap
  an.add(mesh(extrude([[0.0, 0.05], [0.08, 0.04], [0.11, 0.05], [0.03, 0.09]], 0.05, 0.004), mat('shoe', { bias: -0.15 }), 0, -0.058, 0)); // tongue
  for (let i = 0; i < 3; i++) an.add(mesh(taperTube([[0.035 + i * 0.022, 0.0 + 0.033 - i * 0.01, -0.025], [0.04 + i * 0.022, 0.04 - i * 0.01, 0], [0.035 + i * 0.022, 0.033 - i * 0.01, 0.025]], 0.003, 6, 3), mat('lace', { noRim: true })));
  an.add(mesh(lathe(limbProfile(0.07, [0.047, 0.045]), 12), mat('sock')));
}

// ---- pose ----
// p: { hipsY, sway, twist, lean, head:[x,y,z], shR:[x,y,z], elR, wrR:[x,y,z], curlR, thumbR, shL, elL, wrL, curlL, thumbL, thR, knR, thL, knL, breathe }
export function applyPose(J, p) {
  J.hips.position.set(0, (J.hipH ?? 0.95) + (p.hipsY || 0), p.sway || 0);
  if (J.scarfTail) J.scarfTail.rotation.set(0.15 * Math.sin((p.breathe || 0) * 60), 0, 0.25 * (p.lean || 0) + (p.scarfWave || 0));
  J.spine.rotation.set(p.lean2 || 0, p.twist || 0, p.lean || 0);
  const b = 1 + (p.breathe || 0);
  J.torso.scale.set(b, 1 + (p.breathe || 0) * 0.3, b);
  J.head.rotation.set(...(p.head || [0, 0, 0]));
  for (const k of ['R', 'L']) {
    const s = k === 'R' ? 1 : -1;
    const sh = p['sh' + k] || [s * -0.12, 0, 0];
    J['sh' + k].rotation.set(sh[0], sh[1], sh[2]);
    J['el' + k].rotation.set(0, 0, p['el' + k] || 0.12);
    J['wr' + k].rotation.set(...(p['wr' + k] || [0, 0, 0]));
    const c = p['curl' + k] ?? 0.15;
    J['fingers' + k].forEach((f, i) => f.forEach((seg, j) => seg.rotation.set(0, 0, (j === 0 ? 0 : 0) + c * (j === 0 ? 1.1 : 1.25) + i * 0.02)));
    const tc = p['thumb' + k] ?? 0.2;
    J['thumb' + k].forEach((seg, j) => { if (j > 0) seg.rotation.set(0, 0, tc); });
    J['th' + k].rotation.set(s * (p['thSpread' + k] ?? 0.03), 0, p['th' + k] || 0);
    J['kn' + k].rotation.set(0, 0, -(p['kn' + k] || 0));
    J['an' + k].rotation.set(0, 0, (p['kn' + k] || 0) - (p['th' + k] || 0));
  }
}
