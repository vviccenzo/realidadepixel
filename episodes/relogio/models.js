// Episode C hero objects: wristwatch (original design), cell interior, crystal giant (original creature).
import { THREE, ramp } from '../../common/materials.js';
import { mesh, lathe, limbProfile, taperTube, extrude, roundRect, circle, coil, screw, fins } from '../../common/geom.js';

const M = {};
const m = (k, o) => (M[k + JSON.stringify(o || {})] ||= ramp(k, o));
const sin = Math.sin, cos = Math.cos;

export const PERSON = {
  skin: 'skin', top: 'red', bottom: 'metal', belt: 'hair', buckle: 'metal', collar: 'red', shoe: 'ink', sole: 'bone', lace: 'bone', sock: 'bone',
  eyeW: 'bone', iris: 'hair', mouth: 'red', nail: 'skin', hair: 'hair', longSleeve: false,
  hairFn(head, mat) {
    head.add(mesh(lathe([[0.0, 0.25], [0.06, 0.24], [0.09, 0.215], [0.103, 0.17], [0.1, 0.12], [0.094, 0.095]], 18, 1.1, 0.96, Math.PI * 5 / 6, Math.PI * 4 / 3), mat('hair')));
    head.add(mesh(lathe([[0.0, 0.255], [0.062, 0.245], [0.094, 0.215], [0.1, 0.19]], 18, 1.12, 0.97), mat('hair')));
    for (let i = 0; i < 9; i++) { const a = -0.8 + i * 0.2; head.add(mesh(taperTube([[0.05 * cos(a), 0.25, 0.05 * sin(a)], [0.09 * cos(a), 0.25, 0.085 * sin(a)], [0.11 * cos(a), 0.215 - (i % 3) * 0.008, 0.095 * sin(a)]], u => 0.016 * (1 - u * 0.7), 8, 5), mat('hair', { bias: 0.07 * (i % 2) }))); }   // curly top
  },
};

export const GIANT = {
  skin: 'blue', top: 'blue', bottom: 'blue', belt: 'teal', buckle: 'bone', collar: 'teal', shoe: 'ink', sole: 'teal', lace: 'teal', sock: 'blue',
  eyeW: 'gold', iris: 'gold', mouth: 'ink', nail: 'teal', hair: 'teal', longSleeve: true, gloves: true, glove: 'blue',
  hairFn(head, mat) {   // crown of crystal shards instead of hair
    for (let i = 0; i < 7; i++) { const a = -1.2 + i * 0.4; head.add(shard(0.02, 0.12 + (i % 2) * 0.05, mat('teal', { bias: 0.1 })).rotateZ(-0.3 * cos(a)).rotateX(0.4 * sin(a)).translateY(0.2).translateX(-0.03 + 0.04 * cos(a)).translateZ(0.07 * sin(a))); }
  },
  chestDetail(spine, mat) {
    for (let i = 0; i < 6; i++) { const a = i * 1.05; spine.add(shard(0.03, 0.14 + (i % 3) * 0.04, mat('teal')).rotateX(0.5 * sin(a)).rotateZ(-0.6).translateX(-0.1).translateY(0.35 + 0.05 * cos(a)).translateZ(0.12 * sin(a))); }
  },
};
// faceted crystal shard: extruded hexagon with a pointed lathe tip (not a plain primitive)
export function shard(r, h, mat) {
  const g = new THREE.Group();
  g.add(mesh(lathe([[0, 0], [r, 0.0], [r * 1.05, h * 0.65], [0, h]], 6), mat));
  g.add(mesh(lathe([[0, h * 0.1], [r * 0.45, h * 0.2], [r * 0.5, h * 0.6], [0, h * 0.8]], 6), m('bone', { emit: true, noOutline: true }), 0.0, 0, r * 0.2));
  return g;
}

// ---------- wristwatch: case, bezel, crystal, dial, hands, crown, strap links, buckle, internals in cutaway ----------
export function buildWatch() {
  const g = new THREE.Group(), A = {}, R = {};
  const anchor = (n, x, y, z) => { const o = new THREE.Object3D(); o.position.set(x, y, z); g.add(o); A[n] = o; };
  const steel = m('metal'), dark = m('metal', { bias: -0.25 });
  // case (cutaway on one side) with lugs, bezel ridges, glass dome, dial
  g.add(mesh(lathe([[0.0, -0.006], [0.022, -0.006], [0.024, -0.002], [0.024, 0.006], [0.021, 0.008]], 24, 1, 1, Math.PI * 0.75, Math.PI * 1.5), steel));
  for (let i = 0; i < 24; i++) { const a = i / 24 * Math.PI * 2; g.add(mesh(new THREE.BoxGeometry(0.0018, 0.0016, 0.003), m('metal', { bias: 0.1 + (i % 2) * 0.15 }), 0.0225 * cos(a), 0.0082, 0.0225 * sin(a)).rotateY(-a)); }
  const face = new THREE.Group(); g.add(face); R.face = face;     // hidden in chapter 2 to reveal the internals
  face.add(mesh(lathe([[0.0, 0.0103], [0.019, 0.0095], [0.02, 0.008]], 20), m('teal', { bias: 0.3, noOutline: true })));
  face.add(mesh(new THREE.CircleGeometry(0.019, 24).rotateX(-Math.PI / 2), m('ink', { noRim: true }), 0, 0.0075, 0));
  for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; face.add(mesh(new THREE.BoxGeometry(i % 3 ? 0.0015 : 0.002, 0.001, i % 3 ? 0.003 : 0.005), m('bone', { emit: true }), 0.015 * cos(a), 0.008, 0.015 * sin(a)).rotateY(-a)); }
  const hands = new THREE.Group(); hands.position.y = 0.0085; face.add(hands); R.hands = hands;
  hands.add(mesh(new THREE.BoxGeometry(0.0013, 0.0008, 0.012), m('gold', { emit: true }), 0, 0, 0.006));
  hands.add(mesh(new THREE.BoxGeometry(0.0018, 0.0008, 0.008), m('bone', { emit: true }), 0.004, 0.0003, 0).rotateY(1.2));
  face.add(mesh(new THREE.TorusGeometry(0.0055, 0.0012, 4, 12).rotateX(Math.PI / 2), m('teal', { emit: true }), 0, 0.0083, 0));   // the "core" button ring
  // crown (knurled) + two pushers
  g.add(mesh(lathe([[0, 0], [0.004, 0], [0.004, 0.006], [0, 0.006]], 10).rotateZ(-Math.PI / 2), m('gold', { stripe: { axis: [0, 0, 1], freq: 900, amt: 0.2 } }), 0.024, 0.001, 0));
  for (const z of [-0.008, 0.008]) g.add(mesh(lathe([[0, 0], [0.002, 0], [0.002, 0.004], [0, 0.004]], 8).rotateZ(-Math.PI / 2), steel, 0.023, 0.001, z));
  // strap: articulated links wrapped all the way round the forearm (arm axis = local -x, centre below the case), lugs + buckle underneath
  { const cy = -0.026, r0 = 0.0254, th = 0.0034, n = 18, a0 = 0.95, a1 = Math.PI * 2 - 0.95;
    for (let i = 0; i < n; i++) {
      const a = a0 + (a1 - a0) * (i + 0.5) / n, len = (r0 + th / 2) * (a1 - a0) / n * 0.92;
      const l = mesh(new THREE.BoxGeometry(0.02, th, len), m('hair', { bias: -0.06 * (i % 2) }), 0, cy + (r0 + th / 2) * cos(a), (r0 + th / 2) * sin(a));
      l.rotation.x = a; g.add(l);
    }
    for (const s of [-1, 1]) { const l = mesh(new THREE.BoxGeometry(0.016, 0.004, 0.009), steel, 0, -0.0075, s * 0.0215); l.rotation.x = s * 0.55; g.add(l); }   // lugs: case to strap
    const b = mesh(new THREE.BoxGeometry(0.022, 0.0035, 0.012), steel, 0, cy - r0 - th - 0.0008, 0); g.add(b);   // buckle under the wrist
    g.add(mesh(new THREE.BoxGeometry(0.0025, 0.004, 0.012), m('metal', { bias: 0.25 }), 0, cy - r0 - th - 0.002, 0));
  }
  // internals visible through the cutaway: Li-ion cell, PCB with chips, antenna coil, haptic motor, screws
  g.add(mesh(lathe([[0, -0.004], [0.014, -0.004], [0.015, -0.003], [0.015, 0.0], [0, 0.0]], 18), m('gold'), -0.003, 0.0, 0.002));
  g.add(mesh(extrude(roundRect(0.03, 0.02, 0.004), 0.0012, 0.0003).rotateX(Math.PI / 2), m('green'), 0, 0.0025, 0));
  for (let i = 0; i < 6; i++) g.add(mesh(new THREE.BoxGeometry(0.004 + (i % 2) * 0.002, 0.0015, 0.003), m('ink'), -0.01 + (i % 3) * 0.008, 0.0038, -0.005 + Math.floor(i / 3) * 0.008));
  g.add(mesh(coil(0.008, 0.002, 6, 0.0006, 0.004), m('gold', { bias: -0.1 }), 0.006, 0, 0.0));
  g.add(mesh(lathe([[0, -0.003], [0.003, -0.003], [0.003, 0.003], [0, 0.003]], 10).rotateZ(Math.PI / 2), dark, -0.012, 0.0, -0.01));
  for (const [x, z] of [[0.017, 0.012], [-0.017, 0.012], [0.017, -0.012], [-0.017, -0.012]]) { const s = screw(0.0015, m('metal', { bias: 0.25 })); s.position.set(x, -0.006, z); s.rotation.x = Math.PI; g.add(s); }
  anchor('battery', -0.003, 0.0, 0.012); anchor('pcb', 0.0, 0.004, -0.006); anchor('antenna', 0.012, 0.004, 0.0); anchor('dial', 0.0, 0.01, 0.0);
  let n = 0; g.traverse(o => { if (o.isMesh) n++; }); g.userData.parts = n;
  g.userData.anchors = A; g.userData.rot = R;
  return g;
}

// ---------- cell interior (micro scene, units = micrometres): membrane, nucleus with pores and DNA, ER with ribosomes, mitochondria ----------
export function buildCell() {
  const g = new THREE.Group(), A = {}, R = {};
  const anchor = (n, x, y, z) => { const o = new THREE.Object3D(); o.position.set(x, y, z); g.add(o); A[n] = o; };
  g.add(mesh(lathe([[0, -6], [3.5, -5.2], [5.8, -2.5], [6.2, 0], [5.8, 2.5], [3.5, 5.2], [0, 6]], 28, 1.2, 1, Math.PI * 0.5, Math.PI), m('red', { bias: 0.25 })));   // membrane (half)
  g.add(mesh(lathe([[0, -2.4], [1.6, -2.0], [2.4, -0.8], [2.5, 0], [2.4, 0.8], [1.6, 2.0], [0, 2.4]], 24, 1, 1, Math.PI * 0.5, Math.PI), m('blue', { bias: -0.1 }), -1.2, 0.6, 0));  // nucleus (half)
  for (let i = 0; i < 14; i++) { const a = i / 14 * Math.PI * 2; g.add(mesh(new THREE.TorusGeometry(0.16, 0.05, 4, 10), m('blue', { bias: 0.3 }), -1.2 + 2.45 * cos(a), 0.6 + 2.45 * sin(a), -0.05)); }   // nuclear pores on the cut rim
  // DNA double helix inside the nucleus, with base-pair rungs
  const dna = new THREE.Group(); dna.position.set(-1.3, 0.6, 0.4); g.add(dna); R.dna = dna;
  for (const ph of [0, Math.PI]) { const pts = []; for (let k = 0; k <= 60; k++) { const u = k / 60, a = u * Math.PI * 6 + ph; pts.push([0.35 * cos(a), -1.6 + u * 3.2, 0.35 * sin(a)]); } dna.add(mesh(taperTube(pts, 0.07, 120, 5), m(ph ? 'gold' : 'teal'))); }
  for (let k = 0; k < 18; k++) { const u = (k + 0.5) / 18, a = u * Math.PI * 6; const r = mesh(new THREE.BoxGeometry(0.66, 0.06, 0.06), m(k % 2 ? 'red' : 'green', { bias: 0.15 }), 0, -1.6 + u * 3.2, 0); r.rotation.y = -a; dna.add(r); }
  // endoplasmic reticulum folds dotted with ribosomes; protein chains growing out of ribosomes
  for (let f = 0; f < 4; f++) {
    const pts = []; for (let k = 0; k <= 16; k++) { const u = k / 16; pts.push([1.6 + f * 0.55, -3 + u * 6.2, 0.4 + 0.5 * sin(u * 9 + f)]); }
    g.add(mesh(taperTube(pts, 0.12, 40, 6), m('teal', { bias: -0.1 })));
    for (let k = 0; k < 7; k++) g.add(mesh(new THREE.SphereGeometry(0.13, 7, 5), m('hair', { bias: 0.2 }), 1.6 + f * 0.55 + 0.15, -2.6 + k * 0.85, 0.55 + 0.5 * sin(k * 1.2 + f)));
  }
  const chains = new THREE.Group(); g.add(chains); R.chains = chains;
  for (let c = 0; c < 4; c++) { const pts = []; for (let k = 0; k <= 12; k++) { const u = k / 12; pts.push([1.9 + c * 0.55 + u * 1.2, -1.2 + c * 0.9 + 0.3 * sin(u * 10), 0.7 + 0.25 * cos(u * 8)]); } chains.add(mesh(taperTube(pts, 0.045, 30, 4), m('green', { bias: 0.1 }))); }
  // mitochondria (three, with cristae ridges via stripes)
  for (const [x, y, z, r] of [[3.6, 3.2, 0.2, 0.3], [-3.6, -3.0, 0.3, -0.5], [4.4, -3.2, 0.1, 0.8]]) {
    const mt = mesh(lathe([[0, -0.9], [0.35, -0.75], [0.45, 0], [0.35, 0.75], [0, 0.9]], 12), ramp('gold', { stripe: { axis: [0, 1, 0], freq: 4, amt: 0.2 } }), x, y, z); mt.rotation.z = r; g.add(mt);
  }
  anchor('nucleus', -1.2, 0.6, 2.0); anchor('pore', 0.9, 1.6, 0.6); anchor('ribo', 2.3, 0.0, 0.8); anchor('mito', 3.6, 3.2, 0.5); anchor('mito2', 4.4, -3.2, 0.4); anchor('chainOut', 3.6, -0.5, 0.9); anchor('dnaA', -1.3, 1.6, 0.9);
  let n = 0; g.traverse(o => { if (o.isMesh) n++; }); g.userData.parts = n;
  g.userData.anchors = A; g.userData.rot = R;
  return g;
}
