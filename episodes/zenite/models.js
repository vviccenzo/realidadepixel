// Episode B hero objects: the fighter (original design), flywheel core with generator, palm laser emitter.
import { THREE, ramp } from '../../common/materials.js';
import { mesh, lathe, limbProfile, taperTube, extrude, roundRect, coil, bearing, screw, fins } from '../../common/geom.js';

const M = {};
const m = (k, o) => (M[k + JSON.stringify(o || {})] ||= ramp(k, o));
const sin = Math.sin, cos = Math.cos;

export const FIGHTER = {
  skin: 'skin', top: 'teal', bottom: 'teal', belt: 'gold', buckle: 'red', collar: 'gold', shoe: 'ink', sole: 'gold', lace: 'gold', sock: 'teal',
  eyeW: 'bone', iris: 'teal', mouth: 'red', nail: 'skin', hair: 'red', glove: 'ink', longSleeve: true, gloves: true,
  hairFn(head, mat) {
    // bob cut: crown cap, side panels to the jaw, straight fringe, high ponytail with a tie
    head.add(mesh(lathe([[0.0, 0.248], [0.055, 0.238], [0.088, 0.212], [0.103, 0.17], [0.104, 0.12], [0.1, 0.06], [0.094, 0.04]], 20, 1.1, 0.98, Math.PI * 5 / 6, Math.PI * 4 / 3), mat('hair')));
    head.add(mesh(lathe([[0.0, 0.25], [0.06, 0.24], [0.092, 0.21], [0.098, 0.185]], 20, 1.12, 0.98), mat('hair')));
    for (let i = 0; i < 7; i++) { const a = -0.6 + i * 0.2; head.add(mesh(taperTube([[0.07 * cos(a), 0.238, 0.07 * sin(a)], [0.1 * cos(a), 0.205, 0.088 * sin(a)], [0.104 * cos(a), 0.165, 0.09 * sin(a)]], u => 0.014 * (1 - u * 0.5), 8, 5), mat('hair', { bias: 0.06 * (i % 2) }))); }
    for (const z of [-1, 1]) for (let k = 0; k < 3; k++) head.add(mesh(taperTube([[0.02 - k * 0.03, 0.19, z * 0.096], [0.025 - k * 0.03, 0.11, z * 0.104], [0.03 - k * 0.03, 0.045, z * 0.098]], u => 0.012 * (1 - u * 0.3), 8, 5), mat('hair', { bias: -0.05 * k })));
    head.add(mesh(lathe([[0, 0], [0.022, -0.004], [0.022, 0.006], [0, 0.01]], 10).rotateZ(Math.PI / 2), mat('gold'), -0.1, 0.205, 0));   // hair tie
    head.add(mesh(taperTube([[-0.105, 0.205, 0], [-0.15, 0.2, 0], [-0.18, 0.15, 0.0], [-0.17, 0.07, 0.01]], u => 0.026 * (1 - u * 0.75), 20, 7), mat('hair')));
  },
  chestDetail(spine, mat) {
    // chest plate with a round window over the core
    spine.add(mesh(lathe([[0.15, 0.25], [0.168, 0.3], [0.17, 0.38], [0.155, 0.43]], 18, 0.76, 1.18, Math.PI * 0.2, Math.PI * 0.6), mat('gold', { bias: -0.1 })));
    spine.add(mesh(new THREE.TorusGeometry(0.06, 0.009, 6, 20).rotateY(Math.PI / 2), mat('gold'), 0.128, 0.33, 0));
    for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2; spine.add(screw(0.005, mat('metal')).rotateZ(-Math.PI / 2).translateY(0.13).translateX(0.33 + 0.075 * sin(a) - 0.33).translateZ(0.075 * cos(a))); }
  },
};

// ---------- flywheel core: disc, shaft + key, ball bearings, vacuum housing, PM generator, cables (axis = local y) ----------
export function buildCore() {
  const g = new THREE.Group(), A = {}, R = {};
  const anchor = (p, n, x, y, z) => { const o = new THREE.Object3D(); o.position.set(x, y, z); p.add(o); A[n] = o; };
  const steel = m('metal'), dark = m('metal', { bias: -0.25 }), cop = m('gold', { bias: -0.1 });
  const rotor = new THREE.Group(); g.add(rotor); R.rotor = rotor;
  rotor.add(mesh(lathe([[0.012, -0.012], [0.03, -0.008], [0.06, -0.006], [0.07, -0.015], [0.08, -0.015], [0.08, 0.015], [0.07, 0.015], [0.06, 0.006], [0.03, 0.008], [0.012, 0.012]], 28), steel));
  for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2; rotor.add(mesh(new THREE.CylinderGeometry(0.009, 0.009, 0.016, 10), m('ink', { noRim: true }), 0.045 * cos(a), 0, 0.045 * sin(a))); }   // lightening holes
  rotor.add(mesh(new THREE.BoxGeometry(0.006, 0.032, 0.008), m('red'), 0.08, 0, 0));                 // balance mark
  rotor.add(mesh(lathe([[0.006, -0.07], [0.006, 0.07]], 10), m('metal', { bias: 0.2 })));             // shaft
  rotor.add(mesh(new THREE.BoxGeometry(0.004, 0.02, 0.003), m('gold'), 0.007, 0.035, 0));             // key
  for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2; rotor.add(mesh(new THREE.BoxGeometry(0.008, 0.008, 0.01), i % 2 ? m('red') : m('blue'), 0.022 * cos(a), 0.044, 0.022 * sin(a))); }   // generator rotor magnets
  for (const y of [-0.055, 0.055]) g.add(bearing(0.006, 0.016, 0.01, 8, { race: m('metal', { bias: 0.1 }), ball: m('metal', { bias: 0.3 }), cage: m('gold') }).translateY(y));
  // stator with 12 wound coils
  g.add(mesh(lathe([[0.032, 0.036], [0.04, 0.036], [0.04, 0.052], [0.032, 0.052]], 24), dark));
  for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; const c = mesh(coil(0.006, 0.014, 5, 0.0016, 0), cop); c.rotation.z = Math.PI / 2; c.rotation.y = -a; c.position.set(0.036 * cos(a), 0.044, 0.036 * sin(a)); g.add(c); }
  // housing: two halves with flanges, cutaway window, 8 bolts, vacuum port, brackets
  g.add(mesh(lathe([[0.012, -0.03], [0.09, -0.03], [0.094, -0.022], [0.094, 0.0]], 28, 1, 1, Math.PI * 0.9, Math.PI * 1.2), m('metal', { bias: -0.1 })));
  g.add(mesh(lathe([[0.094, 0.0], [0.094, 0.022], [0.09, 0.03], [0.05, 0.03], [0.045, 0.06], [0.012, 0.06]], 28, 1, 1, Math.PI * 0.9, Math.PI * 1.2), m('metal', { bias: -0.1 })));
  g.add(mesh(lathe([[0.094, -0.004], [0.104, -0.004], [0.104, 0.004], [0.094, 0.004]], 28, 1, 1, Math.PI * 0.9, Math.PI * 1.2), m('gold')));
  for (let i = 0; i < 8; i++) { const a = Math.PI * 0.95 + i / 7 * Math.PI * 1.1; g.add(screw(0.004, m('metal', { bias: 0.25 })).translateX(0.1 * sin(a)).translateZ(0.1 * cos(a)).translateY(0.004)); }
  g.add(mesh(lathe([[0.006, 0], [0.008, 0.0], [0.008, 0.02], [0.011, 0.022], [0.011, 0.028], [0.0, 0.028]], 10).rotateZ(Math.PI / 2), m('metal', { bias: 0.1 }), -0.095, -0.01, 0));
  for (const z of [-0.07, 0.07]) g.add(mesh(extrude([[0, 0], [0.02, 0], [0.02, 0.012], [0.006, 0.04], [0, 0.04]], 0.008, 0.002), dark, -0.06, -0.02, z).rotateZ(Math.PI));
  // output cables (three phases)
  ['red', 'gold', 'ink'].forEach((c, i) => g.add(mesh(taperTube([[0.03, 0.06, -0.01 + i * 0.01], [0.05, 0.1, 0.01 + i * 0.01], [0.03, 0.14, 0.06]], 0.004, 12, 5), m(c))));
  // fiction glow rings (only shown in the fiction chapter)
  const fic = new THREE.Group(); g.add(fic); R.fic = fic;
  for (const [r, c] of [[0.11, 'gold'], [0.09, 'teal'], [0.07, 'red']]) fic.add(mesh(new THREE.TorusGeometry(r, 0.008, 6, 24), m(c, { emit: true, noOutline: true })));
  anchor(g, 'genN', 0.04, 0.05, 0.03); anchor(g, 'hub', 0.0, 0.02, 0.0); anchor(g, 'housing', 0.08, -0.02, 0.06); anchor(g, 'bearingA', 0.016, -0.055, 0.0);
  for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2; anchor(g, 'rim' + i, 0.078 * cos(a), 0.0, 0.078 * sin(a)); }
  anchor(g, 'cableOut', 0.03, 0.14, 0.06);
  g.userData.anchors = A; g.userData.rot = R;
  let n = 0; g.traverse(o => { if (o.isMesh) n++; }); g.userData.parts = n;
  return g;
}

// ---------- palm laser emitter (hand frame: palm faces +x, fingers along -y) ----------
export function buildEmitter() {
  const g = new THREE.Group(), A = {};
  const steel = m('metal'), dark = m('metal', { bias: -0.25 });
  g.add(mesh(lathe([[0.0, 0.0], [0.03, 0.0], [0.032, 0.006], [0.028, 0.012], [0.0, 0.012]], 18).rotateZ(-Math.PI / 2), steel, 0.016, -0.05, 0));
  g.add(mesh(new THREE.TorusGeometry(0.03, 0.003, 4, 18).rotateY(Math.PI / 2), m('gold'), 0.03, -0.05, 0));
  g.add(mesh(lathe([[0, 0.0], [0.018, 0.0], [0.02, 0.004], [0, 0.008]], 14).rotateZ(-Math.PI / 2), m('teal', { bias: 0.2 }), 0.028, -0.05, 0));
  for (let i = 0; i < 6; i++) g.add(mesh(new THREE.BoxGeometry(0.004, 0.006, 0.01), m('blue', { bias: 0.2 }), 0.022, -0.056 + (i % 3) * 0.006, -0.006 + Math.floor(i / 3) * 0.012));
  for (let i = 0; i < 4; i++) { const a = i / 4 * Math.PI * 2 + 0.78; const sc = screw(0.0025, m('metal', { bias: 0.2 })); sc.rotation.z = -Math.PI / 2; sc.position.set(0.027, -0.05 + 0.024 * sin(a), 0.024 * cos(a)); g.add(sc); }
  g.add(fins(6, 0.05, 0.012, 0.003, 0.012, dark).rotateZ(Math.PI / 2).translateY(0.022).translateX(-0.05));      // fins on the back of the hand
  g.add(mesh(taperTube(Array.from({ length: 17 }, (_, i) => { const a = i / 16 * Math.PI * 2; return [0.026 * cos(a), -0.008, 0.042 * sin(a)]; }), 0.005, 32, 4, true), m('gold', { bias: -0.15 })));     // wrist strap
  g.add(mesh(lathe([[0.0, 0], [0.008, 0], [0.009, 0.02], [0.0, 0.02]], 10), m('ink'), -0.02, 0.0, 0.03));    // cable boot
  const a = new THREE.Object3D(); a.position.set(0.034, -0.05, 0); g.add(a); A.emitter = a;
  g.userData.anchors = A;
  let n = 0; g.traverse(o => { if (o.isMesh) n++; }); g.userData.parts = n;
  return g;
}
