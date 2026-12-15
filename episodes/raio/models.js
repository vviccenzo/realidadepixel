// Episode A hero objects: anatomy (torso organs, arm), mitochondrion + myofibrils, squeeze-generator laser gauntlet, target.
import { THREE, ramp } from '../../common/materials.js';
import { protagonist } from '../../common/protagonist.js';
import { mesh, group, lathe, limbProfile, taperTube, tube, extrude, roundRect, circle, gear, coil, bearing, screw, fins, V3 } from '../../common/geom.js';

const M = {};
const m = (k, o) => (M[k + JSON.stringify(o || {})] ||= ramp(k, o));
const fiber = (o = {}) => ramp('red', { stripe: { axis: [0, 1, 0], freq: 260, amt: 0.16 }, ...o });
const sin = Math.sin, cos = Math.cos;

// ---------- character style (original design: hoodie-less tee, short hair) ----------
export const HERO = protagonist();

// ---------- torso organs, skeleton and vessels (spine frame: y 0 = waist, 0.5 = neck) ----------
export function buildTorsoOrgans() {
  const g = new THREE.Group(), A = {};
  const anchor = (n, x, y, z) => { const o = new THREE.Object3D(); o.position.set(x, y, z); g.add(o); A[n] = o; };
  // spine: 14 vertebrae + discs
  for (let i = 0; i < 14; i++) {
    const y = -0.02 + i * 0.036;
    g.add(mesh(lathe([[0.0, 0], [0.022, 0.002], [0.024, 0.014], [0.022, 0.026], [0, 0.028]], 10, 1, 1.3), m('bone'), -0.085, y, 0));
    g.add(mesh(extrude([[0, -0.006], [0.028, -0.004], [0.03, 0.004], [0, 0.006]], 0.008, 0.002).rotateY(Math.PI / 2), m('bone', { bias: -0.1 }), -0.11, y + 0.014, 0));
  }
  // ribs: 7 pairs of curved tubes from the spine to the sternum
  for (let i = 0; i < 7; i++) for (const s of [-1, 1]) {
    const y = 0.2 + i * 0.033, pts = [];
    for (let k = 0; k <= 8; k++) { const a = Math.PI * (1 - k / 8); pts.push([0.1 * cos(a) * 0.95 - 0.0, y - k * 0.006 + (i > 4 ? -k * 0.004 : 0), s * 0.15 * sin(a)]); }
    g.add(mesh(taperTube(pts, 0.0065, 18, 4), m('bone')));
  }
  g.add(mesh(extrude(roundRect(0.03, 0.16, 0.01), 0.012, 0.003).rotateY(Math.PI / 2), m('bone'), 0.1, 0.31, 0));  // sternum
  // heart: lobed lathe, atria, aorta arch, vena cava
  const heart = mesh(lathe([[0.0, -0.05], [0.02, -0.04], [0.038, -0.015], [0.044, 0.01], [0.038, 0.03], [0.02, 0.045], [0.0, 0.05]], 14, 1, 0.85), m('red'), 0.03, 0.34, -0.02);
  heart.rotation.set(0.35, 0, -0.4); g.add(heart);
  for (const z of [-0.02, 0.022]) g.add(mesh(lathe([[0, -0.015], [0.018, 0], [0.012, 0.015], [0, 0.02]], 10), m('red', { bias: 0.15 }), 0.02, 0.375, z - 0.02));
  const aorta = [[0.03, 0.38, -0.01], [0.02, 0.43, 0.0], [-0.03, 0.44, 0.01], [-0.06, 0.4, 0.0], [-0.065, 0.25, 0.0], [-0.06, 0.05, 0.0], [-0.06, -0.06, 0.0]];
  g.add(mesh(taperTube(aorta, u => 0.014 - u * 0.004, 40, 6), m('red', { bias: 0.1 })));
  g.add(mesh(taperTube([[0.01, 0.43, 0.0], [0.0, 0.46, 0.07], [0.0, 0.445, 0.14], [0.0, 0.43, 0.175]], 0.0075, 14, 5), m('red', { bias: 0.1 })));    // subclavian to right arm
  g.add(mesh(taperTube([[0.0, 0.43, -0.01], [0.0, 0.46, -0.07], [0.0, 0.445, -0.14], [0.0, 0.43, -0.175]], 0.0075, 14, 5), m('red', { bias: 0.1 })));
  g.add(mesh(taperTube([[0.01, 0.33, 0.03], [-0.03, 0.36, 0.03], [-0.045, 0.2, 0.03], [-0.045, -0.06, 0.03]], 0.012, 30, 6), m('blue')));            // vena cava
  // stomach (J-shaped), liver (two lobes), intestines (coiled), colon frame
  g.add(mesh(taperTube([[0.02, 0.29, -0.06], [0.05, 0.25, -0.1], [0.06, 0.19, -0.09], [0.05, 0.16, -0.03], [0.04, 0.17, 0.02]], u => 0.012 + 0.026 * sin(Math.PI * Math.min(1, u * 1.3)), 30, 8), m('red', { bias: 0.22 })));
  g.add(mesh(lathe([[0, -0.03], [0.05, -0.02], [0.065, 0.0], [0.05, 0.025], [0, 0.03]], 14, 1, 1.4), m('red', { bias: -0.12 }), 0.02, 0.255, 0.07));
  g.add(mesh(lathe([[0, -0.02], [0.035, -0.01], [0.04, 0.0], [0.03, 0.018], [0, 0.02]], 12, 1, 1.2), m('red', { bias: -0.12 }), 0.03, 0.25, -0.0));
  const gut = []; for (let i = 0; i <= 60; i++) { const u = i / 60, a = u * Math.PI * 10; gut.push([0.035 + 0.03 * cos(a * 0.5), 0.15 - u * 0.12 + 0.012 * sin(a), 0.09 * sin(a * 0.9)]); }
  g.add(mesh(taperTube(gut, 0.0115, 160, 6), m('red', { bias: 0.3 })));
  g.add(mesh(taperTube([[0.02, 0.02, 0.11], [0.03, 0.16, 0.12], [0.04, 0.175, 0.0], [0.03, 0.16, -0.12], [0.02, 0.0, -0.11]], 0.017, 40, 7), m('red', { bias: 0.08 })));
  // fat: subcutaneous layer (front belly half-shell) + visceral lobule clusters
  g.add(mesh(lathe([[0.112, 0.0], [0.122, 0.06], [0.12, 0.14], [0.108, 0.2]], 16, 0.8, 1.1, Math.PI * 0.08, Math.PI * 0.84), ramp('gold', { stripe: { axis: [0.3, 1, 0.6], freq: 55, amt: 0.14 } })));
  for (let k = 0; k < 10; k++) { const a = Math.PI * 0.12 + k * 0.08, y = 0.03 + (k % 5) * 0.035; g.add(mesh(new THREE.SphereGeometry(0.013, 7, 5), m('gold', { bias: 0.1 }), 0.125 * 0.8 * sin(a + Math.PI / 2) * 0 + 0.098, y, 0.12 * cos(a + 1.2))); }
  const rnd = (i) => { const x = Math.sin(i * 12.9898) * 43758.5453; return x - Math.floor(x); };
  for (let c = 0; c < 4; c++) for (let k = 0; k < 7; k++) {
    const cx = 0.07, cy = 0.04 + c * 0.035, cz = -0.08 + c * 0.05;
    g.add(mesh(new THREE.SphereGeometry(0.011 + rnd(c * 9 + k) * 0.006, 7, 5), m('gold'), cx + (rnd(k + c) - 0.5) * 0.03, cy + (rnd(k * 3 + c) - 0.5) * 0.03, cz + (rnd(k * 7 + c) - 0.5) * 0.04));
  }
  anchor('fat', 0.11, 0.1, 0.02); anchor('cavaLow', -0.045, 0.1, 0.03); anchor('cavaHigh', -0.04, 0.29, 0.04); anchor('stomach', 0.07, 0.21, -0.07); anchor('aortaLow', -0.06, 0.12, 0); anchor('heart', 0.03, 0.35, -0.02);
  anchor('aortaArch', -0.02, 0.44, 0.01); anchor('subcl', 0, 0.44, 0.14); anchor('gut', 0.06, 0.09, 0);
  g.userData.anchors = A;
  return g;
}

// ---------- right arm anatomy: upper (shoulder frame) + fore (elbow frame); arm points along -y ----------
export function buildArmAnatomy() {
  const up = new THREE.Group(), fore = new THREE.Group(), A = {};
  const anchor = (p, n, x, y, z) => { const o = new THREE.Object3D(); o.position.set(x, y, z); p.add(o); A[n] = o; };
  // humerus with head and condyles
  up.add(mesh(lathe([[0.0, 0.012], [0.022, 0.006], [0.016, -0.03], [0.011, -0.1], [0.011, -0.2], [0.015, -0.255], [0.0, -0.27]], 10), m('bone')));
  up.add(mesh(new THREE.SphereGeometry(0.024, 10, 8), m('bone'), -0.004, 0.0, -0.004));
  up.add(mesh(lathe([[0, -0.012], [0.014, -0.006], [0.016, 0.006], [0, 0.012]], 10).rotateX(Math.PI / 2), m('bone'), 0.0, -0.272, 0.0));
  // biceps: 9 striated fibres bulging forward (+x), tendons at both ends
  const bic = new THREE.Group(); up.add(bic); A.bicepsGroup = bic;
  for (let i = 0; i < 9; i++) {
    const z0 = (i - 4) * 0.005, bul = 0.012 + (1 - Math.abs(i - 4) / 4) * 0.012;
    bic.add(mesh(taperTube([[0.016, -0.045, z0 * 0.6], [0.026 + bul, -0.13, z0 * 1.7], [0.028 + bul * 0.7, -0.19, z0 * 1.5], [0.018, -0.245, z0 * 0.5]], u => 0.0025 + 0.0058 * sin(Math.PI * u), 22, 5), fiber()));
  }
  up.add(mesh(taperTube([[0.004, 0.012, -0.004], [0.012, -0.02, -0.002], [0.016, -0.046, 0]], 0.0035, 8, 4), m('bone', { bias: 0.15 })));
  up.add(mesh(taperTube([[0.016, 0.005, 0.01], [0.016, -0.025, 0.004], [0.017, -0.047, 0.002]], 0.003, 8, 4), m('bone', { bias: 0.15 })));
  // triceps (back, -x): 7 fibres
  for (let i = 0; i < 7; i++) {
    const z0 = (i - 3) * 0.006;
    up.add(mesh(taperTube([[-0.014, -0.03, z0 * 0.5], [-0.032, -0.12, z0 * 1.5], [-0.028, -0.2, z0 * 1.3], [-0.016, -0.262, z0 * 0.4]], u => 0.0025 + 0.0055 * sin(Math.PI * u), 20, 5), fiber({ bias: -0.05 })));
  }
  up.add(mesh(taperTube([[-0.016, -0.26, 0], [-0.014, -0.29, 0], [-0.008, -0.305, 0]], 0.004, 6, 4), m('bone', { bias: 0.15 })));
  // deltoid cap: 6 fibres over the shoulder
  for (let i = 0; i < 6; i++) { const a = -1.2 + i * 0.48; up.add(mesh(taperTube([[0.02 * cos(a), 0.03, 0.03 * sin(a)], [0.042 * cos(a), -0.02, 0.046 * sin(a)], [0.028 * cos(a) * 0.6, -0.11, 0.032 * sin(a) * 0.6]], u => 0.004 + 0.006 * sin(Math.PI * u), 14, 5), fiber({ bias: 0.05 }))); }
  // brachial artery with branches, basilic vein, median nerve (medial side, -z)
  up.add(mesh(taperTube([[0.0, 0.01, -0.03], [0.006, -0.1, -0.034], [0.012, -0.2, -0.03], [0.018, -0.28, -0.012]], 0.0045, 24, 5), m('red', { bias: 0.15 })));
  up.add(mesh(taperTube([[0.008, -0.12, -0.034], [-0.01, -0.16, -0.04], [-0.024, -0.18, -0.03]], u => 0.003 * (1 - u * 0.5), 10, 4), m('red', { bias: 0.15 })));
  up.add(mesh(taperTube([[0.012, -0.2, -0.031], [0.024, -0.23, -0.04], [0.03, -0.25, -0.036]], u => 0.0028 * (1 - u * 0.5), 10, 4), m('red', { bias: 0.15 })));
  up.add(mesh(taperTube([[-0.006, 0.01, -0.036], [-0.004, -0.12, -0.04], [0.004, -0.27, -0.02]], 0.004, 24, 5), m('blue')));
  up.add(mesh(taperTube([[0.002, 0.012, -0.024], [0.004, -0.14, -0.028], [0.01, -0.275, -0.016]], 0.002, 24, 4), m('gold', { bias: 0.25 })));
  // forearm: radius, ulna (+olecranon), flexors, extensors, wrist tendons, radial artery & vein
  fore.add(mesh(lathe([[0, 0.0], [0.011, -0.01], [0.008, -0.08], [0.009, -0.18], [0.014, -0.245], [0, -0.255]], 9), m('bone'), 0, 0, 0.012));
  fore.add(mesh(lathe([[0, 0.025], [0.012, 0.016], [0.011, -0.02], [0.008, -0.12], [0.007, -0.22], [0.01, -0.25], [0, -0.255]], 9), m('bone', { bias: -0.05 }), -0.004, 0, -0.012));
  fore.add(mesh(lathe([[0, -0.01], [0.012, -0.004], [0.012, 0.006], [0, 0.012]], 9), m('bone'), -0.014, 0.012, -0.012));
  const flex = new THREE.Group(); fore.add(flex); A.flexGroup = flex;
  for (let i = 0; i < 8; i++) {
    const z0 = (i - 3.5) * 0.005;
    flex.add(mesh(taperTube([[0.006, -0.0, -0.022 + z0 * 0.3], [0.024, -0.06, z0 * 1.8], [0.02, -0.14, z0 * 1.4], [0.012, -0.2, z0 * 0.8]], u => 0.002 + 0.0055 * sin(Math.PI * u), 20, 5), fiber({ bias: 0.04 })));
  }
  for (let i = 0; i < 5; i++) fore.add(mesh(taperTube([[0.012, -0.19, (i - 2) * 0.005], [0.014, -0.23, (i - 2) * 0.007], [0.014, -0.265, (i - 2) * 0.012]], 0.0018, 8, 4), m('bone', { bias: 0.2 })));
  for (let i = 0; i < 6; i++) { const z0 = (i - 2.5) * 0.006; fore.add(mesh(taperTube([[-0.012, -0.0, z0 * 0.3], [-0.024, -0.07, z0 * 1.6], [-0.018, -0.15, z0 * 1.2], [-0.01, -0.21, z0 * 0.6]], u => 0.002 + 0.0048 * sin(Math.PI * u), 18, 5), fiber({ bias: -0.06 }))); }
  fore.add(mesh(taperTube([[0.016, 0.0, -0.012], [0.02, -0.12, 0.012], [0.016, -0.25, 0.018]], 0.0035, 20, 5), m('red', { bias: 0.15 })));
  fore.add(mesh(taperTube([[0.002, 0.0, -0.026], [0.008, -0.13, -0.024], [0.01, -0.25, -0.016]], 0.0032, 20, 5), m('blue')));
  anchor(up, 'shoulderA', 0.006, -0.03, -0.03); anchor(up, 'armA', 0.01, -0.15, -0.034); anchor(up, 'biceps', 0.042, -0.15, 0);
  anchor(fore, 'foreA', 0.018, -0.1, 0.012); anchor(fore, 'flexMid', 0.026, -0.08, 0); anchor(fore, 'wristT', 0.014, -0.24, 0);
  return { up, fore, A };
}

// ---------- mitochondrion between myofibrils, with a capillary (micro scene, units = micrometres) ----------
export function buildMicro() {
  const g = new THREE.Group(), A = {};
  const anchor = (n, x, y, z) => { const o = new THREE.Object3D(); o.position.set(x, y, z); g.add(o); A[n] = o; };
  // myofibrils with sarcomere striations + Z-discs
  for (let i = 0; i < 6; i++) {
    const y = -1.3 + (i % 3) * 0.55 + (i > 2 ? 1.9 : 0), z = i > 2 ? -0.35 : -0.6;
    g.add(mesh(lathe(limbProfile(7, [0.22, 0.22]), 12).rotateZ(Math.PI / 2), ramp('red', { stripe: { axis: [1, 0, 0], freq: 2.2, amt: 0.22 }, bias: -0.04 }), -3.5, y, z));
    for (let k = 0; k < 8; k++) g.add(mesh(new THREE.TorusGeometry(0.225, 0.03, 4, 14).rotateY(Math.PI / 2), m('red', { bias: -0.3 }), -3.3 + k * 0.9, y, z));
  }
  // mitochondrion: half-cut outer membrane, inner membrane, cristae folds with ATP synthase knobs, matrix granules
  const mito = new THREE.Group(); g.add(mito); A.mitoGroup = mito;
  const prof = [[0, -1.1], [0.32, -1.0], [0.5, -0.7], [0.56, -0.2], [0.56, 0.2], [0.5, 0.7], [0.32, 1.0], [0, 1.1]];
  mito.add(mesh(lathe(prof, 20, 1, 1, Math.PI * 0.5, Math.PI).rotateZ(Math.PI / 2), m('gold')));
  mito.add(mesh(lathe(prof.map(([r, y]) => [r * 0.88, y * 0.94]), 20, 1, 1, Math.PI * 0.5, Math.PI).rotateZ(Math.PI / 2), m('gold', { bias: -0.15 })));
  for (let c = 0; c < 8; c++) {
    const x = -0.75 + c * 0.21, hgt = 0.42 * Math.sqrt(Math.max(0.05, 1 - (x / 0.95) ** 2)), sgn = c % 2 ? 1 : -1;
    const pts = []; for (let k = 0; k <= 10; k++) { const u = k / 10; pts.push([x + 0.04 * sin(u * Math.PI * 3), sgn * (hgt - u * hgt * 1.3), 0]); }
    mito.add(mesh(taperTube(pts, 0.035, 20, 5), m('red', { bias: 0.25 })));
    const tip = sgn * (hgt - hgt * 1.3), base = sgn * hgt, sh = [];
    for (let k = 0; k <= 8; k++) { const u = k / 8; sh.push([x - 0.05 + 0.02 * u + 0.025 * sin(u * 9), base + (tip - base) * u]); }
    for (let k = 8; k >= 0; k--) { const u = k / 8; sh.push([x + 0.05 - 0.02 * u + 0.025 * sin(u * 9), base + (tip - base) * u]); }
    mito.add(mesh(extrude(sh, 0.55, 0.025), m('red', { bias: 0.1 }), 0, 0, -0.14));
    for (let k = 0; k < 5; k++) mito.add(mesh(new THREE.SphereGeometry(0.03, 5, 4), m('teal'), x + 0.045, sgn * (hgt - k * hgt * 0.26), 0.05));
  }
  for (let k = 0; k < 14; k++) mito.add(mesh(new THREE.SphereGeometry(0.025, 5, 4), m('metal'), -0.8 + (k * 0.123) % 1.6, ((k * 0.37) % 0.6) - 0.3, 0.12));
  mito.position.set(0, 0.0, 0.1);
  // capillary with red blood cells
  g.add(mesh(lathe(limbProfile(7, [0.3, 0.3]), 14, 1, 1, Math.PI * 0.5, Math.PI).rotateZ(Math.PI / 2), m('red', { bias: 0.2 }), -3.5, -1.65, 0.55));
  for (let k = 0; k < 7; k++) g.add(mesh(lathe([[0, -0.05], [0.18, -0.06], [0.22, 0], [0.18, 0.06], [0, 0.05]], 12).rotateZ(Math.PI / 2 + 0.3 * k), m('red', { bias: -0.1 }), -3 + k * 0.95, -1.65, 0.55));
  anchor('cap0', -3.2, -1.6, 0.6); anchor('cap1', -1.0, -1.4, 0.55); anchor('mitoIn', -0.6, -0.4, 0.25); anchor('mito', 0, 0, 0.3);
  anchor('mitoOut', 0.7, 0.35, 0.25); anchor('fib0', 1.4, 0.75, 0.0); anchor('fib1', 3.2, 0.8, -0.1);
  g.userData.anchors = A;
  return g;
}

// ---------- squeeze-generator laser gauntlet (elbow frame; forearm along -y, dorsal side +x) ----------
export function buildGauntlet() {
  const g = new THREE.Group(), A = {}, rot = {};
  const anchor = (p, n, x, y, z) => { const o = new THREE.Object3D(); o.position.set(x, y, z); p.add(o); A[n] = o; };
  const shell = m('metal'), dark = m('metal', { bias: -0.25 }), trim = m('gold'), cop = m('gold', { bias: -0.1 });
  // bracer: open lathe shell around the forearm + rib bands + straps with buckles
  g.add(mesh(lathe([[0.05, -0.04], [0.053, -0.06], [0.053, -0.2], [0.047, -0.225]], 18, 1, 1, Math.PI * 0.15, Math.PI * 1.7), shell));
  for (const y of [-0.07, -0.13, -0.19]) g.add(mesh(taperTube(Array.from({ length: 15 }, (_, i) => { const a = Math.PI * 0.15 + i / 14 * Math.PI * 1.7; return [0.055 * sin(a), y, 0.055 * cos(a)]; }), 0.004, 28, 4), trim));
  for (const y of [-0.095, -0.17]) {
    g.add(mesh(taperTube(Array.from({ length: 9 }, (_, i) => { const a = -Math.PI * 0.15 + i / 8 * Math.PI * 0.3; return [0.052 * sin(a + Math.PI), y, 0.052 * cos(a + Math.PI)]; }), 0.006, 10, 4), m('hair')));
    g.add(mesh(extrude(roundRect(0.018, 0.014, 0.003), 0.006, 0.0015), trim, -0.053, y, 0).rotateY(Math.PI / 2));
  }
  // generator housing on the back of the forearm, cutaway window
  const gen = new THREE.Group(); gen.position.set(0.07, -0.13, 0); g.add(gen); A.genGroup = gen;
  gen.add(mesh(lathe([[0.0, -0.06], [0.03, -0.06], [0.032, -0.05], [0.032, 0.05], [0.03, 0.06], [0, 0.06]], 18, 1, 1, Math.PI * 0.85, Math.PI * 1.3), shell));
  for (let i = 0; i < 6; i++) gen.add(mesh(extrude(roundRect(0.004, 0.03, 0.0015), 0.006, 0.001), dark, 0.0, -0.035 + i * 0.014, -0.031).rotateY(Math.PI / 2)); // cooling slots
  // stator coils (3 wound coils) around the rotor, rotor magnets, shaft with bearings
  for (let i = 0; i < 3; i++) { const a = i / 3 * Math.PI * 2; const c = mesh(coil(0.009, 0.05, 9, 0.0022, -0.025), cop); c.position.set(0.019 * cos(a), 0, 0.019 * sin(a)); gen.add(c); }
  const rotor = new THREE.Group(); gen.add(rotor); rot.rotor = rotor;
  rotor.add(mesh(lathe([[0.004, -0.045], [0.004, 0.045]], 8), m('metal', { bias: 0.2 })));
  for (let i = 0; i < 4; i++) { const a = i / 4 * Math.PI * 2; rotor.add(mesh(new THREE.BoxGeometry(0.006, 0.03, 0.006), i % 2 ? m('red') : m('blue'), 0.009 * cos(a), 0, 0.009 * sin(a))); }
  for (const y of [-0.05, 0.05]) gen.add(bearing(0.004, 0.011, 0.006, 7, { race: m('metal', { bias: 0.1 }), ball: m('metal', { bias: 0.3 }), cage: trim }).translateY(y));
  // gear train (grip -> pinion -> rotor), real teeth
  const gears = new THREE.Group(); gears.position.set(0.07, -0.205, 0.0); g.add(gears);
  const g1 = mesh(gear(24, 0.022, 0.026, 0.006), trim); g1.rotation.x = Math.PI / 2; const g1p = new THREE.Group(); g1p.add(g1); g1p.position.set(-0.01, 0, 0); gears.add(g1p); rot.g1 = g1p;
  const g2 = mesh(gear(10, 0.009, 0.0125, 0.008), m('metal', { bias: 0.15 })); g2.rotation.x = Math.PI / 2; const g2p = new THREE.Group(); g2p.add(g2); g2p.position.set(0.026, 0.0, 0.0); gears.add(g2p); rot.g2 = g2p;
  const g3 = mesh(gear(18, 0.016, 0.0195, 0.005), trim); g3.rotation.x = Math.PI / 2; const g3p = new THREE.Group(); g3p.add(g3); g3p.position.set(0.026, 0.0, 0.009); gears.add(g3p); rot.g3 = g3p;
  gears.add(mesh(extrude(roundRect(0.08, 0.06, 0.008), 0.004, 0.001), dark, 0.0, 0.0, -0.01).rotateX(Math.PI / 2));
  for (const [x, z] of [[-0.03, 0.02], [0.03, 0.02], [-0.03, -0.02], [0.03, -0.02]]) gears.add(screw(0.003, m('metal', { bias: 0.2 })).translateX(x).translateZ(z));
  // squeeze grip lever with return spring and pivot pin (runs into the palm)
  const lever = new THREE.Group(); lever.position.set(0.02, -0.25, 0); g.add(lever); rot.lever = lever;
  lever.add(mesh(extrude([[0, 0.006], [0.006, -0.03], [0.004, -0.09], [-0.008, -0.1], [-0.006, -0.03], [-0.006, 0.004]], 0.03, 0.003), m('metal', { bias: -0.15 }), 0, 0, 0));
  for (let i = 0; i < 5; i++) lever.add(mesh(extrude(roundRect(0.012, 0.004, 0.0015), 0.032, 0.0008), m('hair', { bias: -0.15 }), -0.001, -0.035 - i * 0.012, 0));
  lever.add(mesh(lathe([[0, -0.018], [0.004, -0.018], [0.004, 0.018], [0, 0.018]], 8).rotateX(Math.PI / 2), m('metal', { bias: 0.25 })));
  g.add(mesh(coil(0.005, 0.03, 7, 0.0013, 0), m('metal', { bias: 0.2 }), 0.035, -0.255, 0.012));
  // PCB with components, cable to the emitter
  const pcb = mesh(extrude(roundRect(0.04, 0.05, 0.004), 0.003, 0.0006), m('green'), 0.05, -0.07, 0.04); pcb.rotation.y = Math.PI / 2 - 0.4; g.add(pcb);
  for (let i = 0; i < 5; i++) g.add(mesh(new THREE.BoxGeometry(0.004, 0.008 + (i % 2) * 0.004, 0.006), m('ink'), 0.053 + (i % 2) * 0.002, -0.06 - i * 0.008, 0.042 + (i % 3) * 0.004));
  g.add(mesh(taperTube([[0.07, -0.19, 0.03], [0.08, -0.27, 0.035], [0.075, -0.33, 0.03], [0.06, -0.37, 0.0]], 0.0045, 24, 5), m('hair', { bias: -0.1 })));
  g.add(mesh(taperTube([[0.072, -0.19, 0.036], [0.083, -0.27, 0.042], [0.079, -0.33, 0.036], [0.064, -0.37, 0.008]], 0.002, 24, 4), m('red')));
  // emitter in front of the fist: barrel, lens, heat-sink fins, diode stack, screws
  const em = new THREE.Group(); em.position.set(0.045, -0.38, 0); g.add(em); A.emGroup = em;
  em.add(mesh(lathe([[0.0, 0.03], [0.024, 0.03], [0.026, 0.02], [0.022, -0.03], [0.026, -0.035], [0.02, -0.05], [0.0, -0.05]], 18), shell));
  for (const y of [0.0, -0.015, -0.03]) em.add(mesh(new THREE.TorusGeometry(0.025, 0.003, 4, 18).rotateX(Math.PI / 2), trim, 0, y, 0));
  em.add(mesh(lathe([[0, -0.051], [0.014, -0.05], [0.016, -0.046], [0, -0.042]], 14), m('teal', { emit: false, bias: 0.25 })));
  em.add(fins(7, 0.028, 0.03, 0.002, 0.007, dark).rotateZ(Math.PI / 2).translateY(-0.03).translateX(0.01));
  for (let i = 0; i < 4; i++) em.add(mesh(new THREE.BoxGeometry(0.006, 0.004, 0.012), m('blue', { bias: 0.2 }), -0.006 + i * 0.004, -0.04, 0));
  for (let i = 0; i < 4; i++) { const a = i / 4 * Math.PI * 2 + 0.4; em.add(screw(0.0025, m('metal', { bias: 0.2 })).translateX(0.02 * cos(a)).translateZ(0.02 * sin(a)).translateY(0.031)); }
  em.add(mesh(new THREE.SphereGeometry(0.003, 6, 4), m('green', { emit: true }), 0.024, 0.01, 0.0));
  anchor(g, 'grip', 0.02, -0.29, 0); anchor(gen, 'gen', 0.02, 0.0, 0.0); anchor(g, 'cable', 0.08, -0.29, 0.035); anchor(em, 'emitter', 0.0, -0.055, 0); anchor(g, 'gearT', 0.07, -0.205, 0.0);
  g.userData.anchors = A; g.userData.rot = rot;
  return g;
}

// ---------- target: steel plate on a welded stand ----------
export function buildTarget() {
  const g = new THREE.Group(), A = {};
  g.add(mesh(extrude(roundRect(0.6, 0.6, 0.03), 0.02, 0.004).rotateY(Math.PI / 2), m('metal'), 0, 1.42, 0));
  for (const [y, z] of [[0.27, 0.27], [0.27, -0.27], [-0.27, 0.27], [-0.27, -0.27], [0, 0.27], [0, -0.27], [0.27, 0], [-0.27, 0]]) { const sc = screw(0.01, m('metal', { bias: 0.2 })); sc.rotation.z = Math.PI / 2; sc.position.set(-0.012, 1.42 + y, z); g.add(sc); }
  g.add(mesh(lathe([[0.022, 0], [0.022, 1.12]], 10), m('metal', { bias: -0.2 }), 0.03, 0, 0));
  for (let i = 0; i < 3; i++) { const a = i / 3 * Math.PI * 2; g.add(mesh(taperTube([[0.03, 0.25, 0], [0.03 + 0.2 * cos(a), 0.02, 0.2 * sin(a)]], 0.014, 6, 5), m('metal', { bias: -0.2 }))); g.add(mesh(extrude(roundRect(0.06, 0.06, 0.01), 0.012, 0.002).rotateX(Math.PI / 2), m('ink'), 0.03 + 0.21 * cos(a), 0.006, 0.21 * sin(a))); }
  g.add(mesh(extrude(roundRect(0.05, 0.08, 0.008), 0.04, 0.003), m('metal', { bias: -0.1 }), 0.03, 1.1, 0));
  const hot = new THREE.Group(); hot.position.set(-0.014, 1.42, 0); g.add(hot); A.hotGroup = hot;
  hot.add(mesh(new THREE.CircleGeometry(0.05, 12).rotateY(-Math.PI / 2), ramp(['#d93a3a', '#ff8a6b', '#ffe14d', '#fff3a8'], { emit: false, noRim: true })));
  hot.add(mesh(new THREE.CircleGeometry(0.022, 10).rotateY(-Math.PI / 2), ramp('bone', { emit: true }), -0.001, 0, 0));
  const a = new THREE.Object3D(); a.position.set(-0.02, 1.42, 0); g.add(a); A.plate = a;
  g.userData.anchors = A;
  return g;
}
