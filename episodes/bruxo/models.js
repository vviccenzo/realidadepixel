// Episode "bruxo": original props only. A night forest and a moss monster, a stone lab with a cauldron,
// a virus and a cell (cutaway), a giant eye (cutaway), a running track with a brake pedal, a heart and a wall, a staircase.
import { THREE, ramp } from '../../common/materials.js';
import { mesh, lathe, taperTube } from '../../common/geom.js';
import { protagonist } from '../../common/protagonist.js';
import { warp, bump, sculpt, smoothIco, trunk, branch, pineTier, canopy, rock, grassClump, mushroom, vine } from './organic.js';
import { mergeGeometries } from 'three/examples/jsm/utils/BufferGeometryUtils.js';

const M = {};
const m = (k, o) => (M[k + JSON.stringify(o || {})] ||= ramp(k, o));
function rnd(seed) { let s = seed >>> 0; return () => { s = (s + 0x6D2B79F5) >>> 0; let t = s; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
const norm = g => { g = g.index ? g.toNonIndexed() : g; if (g.attributes.uv) g.deleteAttribute('uv'); if (g.attributes.uv1) g.deleteAttribute('uv1'); if (!g.attributes.normal) g.computeVertexNormals(); return g; };
const merged = (list, mat) => mesh(mergeGeometries(list.map(norm)), mat);

// an original monster hunter: white hair swept back, dark leather coat, crossbody strap, a gold-and-teal charm, one sword on the back
export const HERO = protagonist({ legScale: 0.92, armScale: 0.95, muscle: 0.12,
  hair: 'bone', top: 'hair', collar: 'hair', bottom: 'ink', belt: 'ink', buckle: 'metal', shoe: 'hair', sole: 'ink', lace: 'ink', sock: 'ink', scarf: null, longSleeve: true,
  hairFn(head, mat) {
    const H = o => mat('hair', { bias: -0.08, ...o });
    head.add(mesh(lathe([[0.0, 0.252], [0.06, 0.244], [0.095, 0.214], [0.107, 0.172], [0.106, 0.15]], 22, 1.1, 0.96), H()));
    head.add(mesh(lathe([[0.106, 0.162], [0.105, 0.13], [0.098, 0.095], [0.086, 0.07]], 22, 1.1, 0.96, Math.PI * 1.5 - 1.35, 2.7), H({ bias: -0.18 })));
    // swept-back spikes: from the hairline over the top, flicking up at the back
    [[-0.06, 0.95], [-0.03, 1.05], [0.0, 1.1], [0.03, 1.05], [0.06, 0.95]].forEach(([z, L]) => head.add(mesh(taperTube([[0.085, 0.215, z], [0.03, 0.27, z * 1.1], [-0.06, 0.27 * L, z * 1.2], [-0.13, 0.24 * L, z * 1.1]], u => 0.028 * (1 - u * 0.8), 12, 5), H())));
    for (const z of [-1, 1]) head.add(mesh(taperTube([[0.1, 0.21, z * 0.07], [0.06, 0.24, z * 0.1], [-0.02, 0.22, z * 0.115]], u => 0.02 * (1 - u * 0.7), 10, 5), H({ bias: 0.05 })));
    // a loose lock over the forehead
    head.add(mesh(taperTube([[0.09, 0.22, 0.03], [0.112, 0.19, 0.045], [0.108, 0.16, 0.05]], u => 0.012 * (1 - u * 0.8), 8, 4), H({ bias: 0.1 })));
  },
});
export function addHunterGear(J) {
  const g = {}, leather = m('hair', { bias: -0.05 }), dark = m('ink', { bias: 0.3 });
  // high coat collar and coat tails at the back
  J.neck.add(mesh(new THREE.CylinderGeometry(0.07, 0.085, 0.07, 14, 1, true), leather, 0, 0.0, 0));
  for (const z of [-1, 1]) { const tail = mesh(new THREE.BoxGeometry(0.02, 0.42, 0.14).translate(0, -0.21, 0), leather, -0.115, 0.06, z * 0.075); tail.rotation.z = -0.12; J.hips.add(tail); }
  // crossbody strap with a buckle, a charm on the chest
  J.spine.add(mesh(taperTube([[0.112, 0.46, -0.11], [0.128, 0.3, -0.02], [0.12, 0.12, 0.08], [0.1, 0.02, 0.15]], 0.013, 20, 5), dark));
  J.spine.add(mesh(taperTube([[-0.1, 0.02, 0.15], [-0.12, 0.2, 0.04], [-0.115, 0.42, -0.08], [-0.05, 0.5, -0.12], [0.05, 0.5, -0.12], [0.112, 0.46, -0.11]], 0.013, 20, 5), dark));
  J.spine.add(mesh(new THREE.BoxGeometry(0.012, 0.035, 0.035), m('metal', { bias: 0.3 }), 0.132, 0.24, 0.0));
  J.spine.add(mesh(new THREE.CircleGeometry(0.026, 12).rotateY(Math.PI / 2), m('gold', { bias: 0.1 }), 0.13, 0.36, 0.03));
  J.spine.add(mesh(new THREE.SphereGeometry(0.011, 8, 6), m('teal', { emit: true, bias: 0.4, noRim: true }), 0.136, 0.36, 0.03));
  // pauldron on the left shoulder
  J.shL.add(mesh(new THREE.SphereGeometry(0.075, 12, 8, 0, Math.PI * 2, 0, Math.PI / 2).scale(1.1, 0.8, 1.15), m('metal', { bias: 0.05 }), 0, -0.005, 0));
  J.shL.add(mesh(new THREE.TorusGeometry(0.075, 0.008, 6, 16).rotateX(Math.PI / 2).scale(1.1, 1, 1.15), m('gold', { bias: -0.2 }), 0, 0.0, 0));
  // a sword on the back, over the right shoulder
  const back = buildSword(); back.position.set(-0.14, -0.05, 0.02); back.rotation.set(-0.55, 0, 0.08); back.scale.setScalar(0.95); J.spine.add(back); g.backSword = back;
  return g;
}

// cat eyes for the hero: gold iris with a slit pupil, sits over each eye (scaled 0 -> 1 by the scene)
export function addCatEyes(J) {
  const eyes = [];
  for (const z of [-1, 1]) { const e = new THREE.Group(); e.position.set(0.0865 + 0.0103, 0.097, z * 0.04); J.head.add(e);
    e.add(mesh(new THREE.CircleGeometry(0.0172, 16).scale(1, 1.12, 1).rotateY(Math.PI / 2), m('gold', { bias: 0.5, emit: true, noRim: true })));
    e.add(mesh(new THREE.CircleGeometry(0.01, 12).scale(0.25, 1.6, 1).rotateY(Math.PI / 2), m('ink', { noRim: true }), 0.0006, 0, 0));
    e.scale.setScalar(0.001); eyes.push(e); }
  return eyes;
}
export function buildSword() {
  const g = new THREE.Group();
  g.add(mesh(new THREE.BoxGeometry(0.035, 0.95, 0.012).translate(0, 0.55, 0), m('metal', { bias: 0.25 })));
  g.add(mesh(new THREE.ConeGeometry(0.025, 0.08, 4).translate(0, 1.06, 0).scale(1, 1, 0.4), m('metal', { bias: 0.25 })));
  g.add(mesh(new THREE.BoxGeometry(0.2, 0.03, 0.04).translate(0, 0.07, 0), m('gold', { bias: -0.1 })));
  g.add(mesh(new THREE.CylinderGeometry(0.018, 0.018, 0.16, 8).translate(0, -0.02, 0), m('hair', { bias: 0.1 })));
  return g;
}
export function buildPhone() { const g = new THREE.Group(); g.add(mesh(new THREE.BoxGeometry(0.075, 0.14, 0.012), m('ink', { bias: 0.3 }))); g.add(mesh(new THREE.BoxGeometry(0.02, 0.02, 0.004), m('bone', { emit: true, bias: 0.5 }), 0, 0.05, 0.008)); return g; }
export function buildDropper() { const g = new THREE.Group(); g.add(mesh(new THREE.CylinderGeometry(0.025, 0.025, 0.07, 10), m('teal', { bias: 0.1 }))); g.add(mesh(new THREE.ConeGeometry(0.012, 0.05, 8).translate(0, 0.06, 0), m('bone'))); return g; }

// ---------- forest ----------
const BARK = { stripe: { axis: [1, 0.05, 0.7], freq: 26, amt: 0.1 } };
export function buildForest() {
  const g = new THREE.Group(), r = rnd(5);
  g.add(mesh(warp(new THREE.CircleGeometry(60, 64, 0).rotateX(-Math.PI / 2), 0.0, 0.3), m('green', { bias: -0.28 })));
  const L = { bark: [], pineA: [], pineB: [], leafA: [], leafB: [], rock: [], moss: [], grass: [], grass2: [], stem: [], cap: [], glow: [], log: [] };
  for (let i = 0; i < 64; i++) { const a = r() * Math.PI * 2, d = 4 + r() * 26, x = Math.cos(a) * d, z = Math.sin(a) * d;
    if (x > -1.5 && x < 13 && Math.abs(z) < 3.4) continue;
    if (x > -4 && x < 3.5 && z > 2 && z < 10) continue;   // the camera path of the 'ask' shot
    if (x > -6 && x < -1 && z > -1 && z < 3.5) continue;   // behind the hero (over-shoulder shots)
    const pine = r() < 0.62, h = pine ? 7 + r() * 6 : 5 + r() * 3, rr = 0.2 + r() * 0.14, seed = i * 13 + 1;
    for (const t of trunk(pine ? h * 0.9 : h * 0.75, rr, seed, pine ? 0.15 : 0.5)) L.bark.push(t.translate(x, 0, z));
    if (pine) { const n = 7; for (let k = 0; k < n; k++) { const u = k / n, tr = (2.3 - 1.9 * u) * (0.8 + r() * 0.3), th = 1.5 + r() * 0.4;
        (k % 2 ? L.pineB : L.pineA).push(pineTier(tr, th, seed + k).translate(x, h * 0.28 + u * h * 0.68, z)); } }
    else { for (let k = 0; k < 3; k++) { const a2 = r() * 6.28; L.bark.push(branch([x, h * 0.5 + k * 0.4, z], [Math.cos(a2) * 0.8, 0.7, Math.sin(a2) * 0.8], 1.6, rr * 0.45, seed + k).translate(0, 0, 0)); }
      for (const c of canopy(x, h * 0.82, z, 2.0 + r() * 0.6, seed, 8)) (r() < 0.5 ? L.leafA : L.leafB).push(c); } }
  // rocks with moss caps, a fallen log, grass, mushrooms (some glowing)
  const onPath = (x, z, m = 0) => x > -3.2 && x < 3.2 && Math.abs(z) < 0.9 + m;   // the hero's walking line (z = 0) stays clear
  for (let i = 0; i < 26; i++) { const x = (r() - 0.25) * 22, z = (r() - 0.5) * 14, s = 0.2 + r() * 0.5, skip = onPath(x, z, s); if (!skip) L.rock.push(rock(s, i * 7 + 3).translate(x, s * 0.25, z));
    if (r() < 0.6 && !skip) L.moss.push(bump(smoothIco(s * 0.8, 2), s * 0.3, 2 / s, i).scale(1, 0.35, 0.8).translate(x, s * 0.5, z)); }
  // the root he trips on: it rises out of the ground, arches across the path and dives back in
  L.log.push(warp(taperTube([[0.42, -0.08, -0.75], [0.46, 0.07, -0.3], [0.5, 0.1, 0.05], [0.46, 0.06, 0.4], [0.4, -0.08, 0.8]], u => 0.08 * (1 - 0.3 * Math.abs(u - 0.5)), 20, 7), 0.015, 6, 12));
  L.moss.push(bump(smoothIco(0.12, 2), 0.05, 10, 3).scale(1.4, 0.5, 1).translate(0.42, 0.0, -0.78), bump(smoothIco(0.1, 2), 0.05, 10, 4).scale(1.4, 0.5, 1).translate(0.4, 0.0, 0.82));
  L.log.push(warp(taperTube([[-2.5, 0.25, -3.6], [0, 0.3, -4.0], [2.8, 0.22, -4.4]], 0.28, 24, 9), 0.06, 2.5, 4));
  L.moss.push(bump(smoothIco(0.4, 2), 0.18, 3, 9).scale(2.2, 0.5, 0.9).translate(0.4, 0.52, -4.05));
  for (let i = 0; i < 150; i++) { const x = (r() - 0.3) * 26, z = (r() - 0.5) * 18; if (x > -0.8 && x < 1.0 && Math.abs(z) < 0.8) continue; (i % 3 ? L.grass : L.grass2).push(grassClump(x, z, 7, 0.35 + r() * 0.35, i)); }
  for (let i = 0; i < 22; i++) { const x = r() * 15 - 3, z = (r() - 0.5) * 11, s = 0.12 + r() * 0.12, [st, cp] = mushroom(x, 0, z, s, i); if (onPath(x, z)) continue; L.stem.push(st); (i % 3 ? L.cap : L.glow).push(cp); }
  const add = (k, mat) => L[k].length && g.add(merged(L[k], mat));
  add('bark', m('hair', { bias: 0.06, ...BARK })); add('log', m('hair', { bias: -0.04, ...BARK }));
  add('pineA', m('green', { bias: -0.12 })); add('pineB', m('teal', { bias: -0.3 })); add('leafA', m('green', { bias: -0.02 })); add('leafB', m('green', { bias: -0.16 }));
  add('rock', m('metal', { bias: 0.0 })); add('moss', m('green', { bias: 0.08 })); add('grass', m('green', { bias: 0.12 })); add('grass2', m('teal', { bias: -0.1 }));
  add('stem', m('bone', { bias: -0.05 })); add('cap', m('red', { bias: -0.05 })); add('glow', m('teal', { emit: true, bias: 0.3, noRim: true }));
  return g;
}
// an original moss troll: a hunched stump body, long root arms with claws, a heavy brow, moss, mushrooms and twigs on the back
export function buildMonster() {
  const g = new THREE.Group(), r = rnd(77);
  const L = { bark: [], dark: [], moss: [], moss2: [], bone: [], stem: [], cap: [], glow: [], vine: [] };
  const shape = v => { v.y *= 1.2; if (v.y > 0.2) v.z *= 1 + 0.4 * (v.y - 0.2); if (v.x < 0 && v.y > 0.1) v.x -= 0.45 * (v.y - 0.1) * (0.3 - v.x); if (v.x > 0 && v.y < 0.1) v.x *= 1 + 0.25 * (0.1 - v.y); };
  L.bark.push(bump(sculpt(smoothIco(1, 4), shape), 0.12, 2.4, 3).translate(0, 1.75, 0));
  // moss mantle on the shoulders and back
  const cap = sculpt(smoothIco(1.07, 4), v => { shape(v); }); const pc = cap.attributes.position;
  for (let i = 0; i < pc.count; i++) if (pc.getY(i) < 0.35 + 0.25 * Math.sin(pc.getX(i) * 4 + pc.getZ(i) * 3)) pc.setXYZ(i, pc.getX(i) * 0.9, pc.getY(i) * 0.9, pc.getZ(i) * 0.9);
  L.moss.push(bump(cap, 0.16, 3.2, 8).translate(0, 1.75, 0));
  // arms: shoulder -> elbow -> wrist, bulging; root fingers with bone claws
  for (const z of [-1, 1]) { const S = [0.05, 2.4, z * 1.12], E = [0.35, 1.55, z * 1.32], Wr = [0.6, 0.85, z * 1.18];
    L.bark.push(warp(taperTube([S, [0.2, 2.0, z * 1.3], E, [0.5, 1.2, z * 1.28], Wr], u => 0.28 * (1 - 0.35 * u) * (1 + 0.22 * Math.sin(u * Math.PI * 2.2)), 28, 9), 0.05, 3, z + 5));
    L.moss2.push(bump(smoothIco(0.3, 2), 0.14, 4, z + 9).scale(1.2, 0.6, 1).translate(S[0] + 0.05, S[1] + 0.1, S[2]));
    L.bark.push(bump(smoothIco(0.2, 2), 0.06, 4, z).translate(Wr[0], Wr[1] - 0.05, Wr[2]));
    for (let f = 0; f < 4; f++) { const off = (f - 1.5) * 0.09, P = [[Wr[0] + 0.05, Wr[1] - 0.1, Wr[2] + off], [Wr[0] + 0.2, Wr[1] - 0.32, Wr[2] + off * 1.4], [Wr[0] + 0.32, Wr[1] - 0.52, Wr[2] + off * 1.6]];
      L.dark.push(taperTube(P, u => 0.06 * (1 - u * 0.5), 10, 5)); L.bone.push(taperTube([P[2], [P[2][0] + 0.1, P[2][1] - 0.1, P[2][2]], [P[2][0] + 0.12, P[2][1] - 0.22, P[2][2]]], u => 0.035 * (1 - u * 0.9), 8, 4)); }
    for (let k = 0; k < 4; k++) L.vine.push(vine([0.25 + k * 0.1, 1.9 - k * 0.2, z * (1.33 + 0.02 * k)], 0.4 + r() * 0.5, 0.025, k + z * 10));
    // legs and feet
    L.bark.push(warp(taperTube([[0, 1.15, z * 0.45], [0.1, 0.6, z * 0.52], [0.12, 0.18, z * 0.5]], u => 0.32 * (1 - 0.3 * u), 14, 8), 0.04, 3, z + 2));
    L.dark.push(bump(smoothIco(0.25, 2), 0.06, 4, z + 4).scale(1.6, 0.55, 1.1).translate(0.3, 0.12, z * 0.5));
    for (let k = 0; k < 3; k++) L.bone.push(taperTube([[0.62, 0.1, z * 0.5 + (k - 1) * 0.12], [0.74, 0.06, z * 0.5 + (k - 1) * 0.14], [0.8, 0.0, z * 0.5 + (k - 1) * 0.15]], u => 0.04 * (1 - u * 0.9), 6, 4)); }
  // twigs on the back, mushrooms on the shoulder
  for (let k = 0; k < 6; k++) { const z = (k - 2.5) * 0.28, b = [-0.55, 2.55 + (k % 2) * 0.1, z]; L.dark.push(taperTube([b, [-0.75, 3.05, z * 1.2], [-0.7 + (k % 2 ? 0.1 : -0.15), 3.45 + (k % 3) * 0.15, z * 1.35]], u => 0.06 * (1 - u * 0.85), 10, 5));
    L.dark.push(taperTube([[-0.74, 3.0, z * 1.2], [-0.95, 3.2, z * 1.4], [-1.0, 3.4, z * 1.45]], u => 0.03 * (1 - u * 0.85), 6, 4)); }
  for (let k = 0; k < 5; k++) { const [st, cp] = mushroom(-0.1 + k * 0.08, 2.75 + (k % 2) * 0.05, 0.75 + k * 0.08, 0.18 + (k % 2) * 0.06, k + 3); L.stem.push(st); (k % 2 ? L.glow : L.cap).push(cp); }
  const head = new THREE.Group(); head.position.set(0.35, 2.85, 0); g.add(head);
  const H = { bark: [], dark: [], moss: [], bone: [], ink: [] };
  H.bark.push(bump(sculpt(smoothIco(0.42, 3), v => { if (v.x > 0.1 && v.y > 0.05) v.y += 0.05; if (v.x > 0 && v.y < -0.08) { v.x += 0.1; v.y -= 0.1; } v.z *= 1.1; }), 0.04, 6, 2));
  H.dark.push(taperTube([[0.36, 0.13, -0.3], [0.47, 0.16, 0], [0.36, 0.13, 0.3]], u => 0.075 * (1 - Math.abs(u - 0.5)), 14, 6));
  for (const z of [-1, 1]) H.ink.push(new THREE.SphereGeometry(0.085, 10, 8).translate(0.38, 0.02, z * 0.16));
  for (let k = 0; k < 6; k++) H.bone.push(new THREE.ConeGeometry(0.03, 0.09, 5).translate(0.5, -0.24, (k - 2.5) * 0.06));
  H.moss.push(bump(new THREE.SphereGeometry(0.44, 16, 10, 0, Math.PI * 2, 0, Math.PI / 2.3), 0.1, 6, 3).translate(-0.06, 0.06, 0));
  head.add(merged(H.bark, m('hair', { bias: 0.1, ...BARK }))); head.add(merged(H.dark, m('hair', { bias: -0.15 }))); head.add(merged(H.ink, m('ink'))); head.add(merged(H.bone, m('bone', { bias: 0.1 }))); head.add(merged(H.moss, m('green', { bias: -0.05 })));
  for (const z of [-1, 1]) head.add(mesh(new THREE.SphereGeometry(0.06, 8, 6), m('red', { emit: true, bias: 0.4, noRim: true }), 0.42, 0.02, z * 0.16));
  const add = (k, mat) => L[k].length && g.add(merged(L[k], mat));
  add('bark', m('hair', { bias: 0.1, ...BARK })); add('dark', m('hair', { bias: -0.12 })); add('moss', m('green', { bias: -0.08 })); add('moss2', m('green', { bias: 0.05 })); add('bone', m('bone', { bias: 0.05 }));
  add('stem', m('bone', { bias: -0.05 })); add('cap', m('red', { bias: 0.0 })); add('glow', m('teal', { emit: true, bias: 0.3, noRim: true })); add('vine', m('green', { bias: 0.15 }));
  g.userData.head = head;
  return g;
}

// ---------- stone lab ----------
export function buildLab() {
  const g = new THREE.Group(), r = rnd(9);
  g.add(mesh(new THREE.BoxGeometry(14, 0.2, 10), m('metal', { bias: -0.1 }), 0, -0.1, 0));
  const stones = [], stones2 = []; for (let y = 0; y < 6; y++) for (let x = -7; x < 7; x += 1.2) (r() < 0.5 ? stones : stones2).push(warp(new THREE.BoxGeometry(1.08, 0.6, 0.3, 4, 3, 1), 0.05, 2.2, x * 7 + y).translate(x + (y % 2) * 0.6, 0.35 + y * 0.66, -3.6));
  g.add(merged(stones, m('metal', { bias: -0.18 }))); g.add(merged(stones2, m('metal', { bias: -0.26 })));
  const flo = []; for (let x = -7; x < 7; x += 1.0) for (let z = -3.4; z < 5; z += 1.0) flo.push(warp(new THREE.BoxGeometry(0.96, 0.08, 0.96, 3, 1, 3), 0.025, 2.5, x * 3 + z).translate(x + 0.5, 0.0, z + 0.5));
  g.add(merged(flo, m('metal', { bias: -0.02 })));
  // hanging herb bundles and chains
  const herb = [], stringG = []; for (let k = 0; k < 6; k++) { const x = -4 + k * 1.4, top = 3.9; stringG.push(vine([x, top, -3.0], 0.5, 0.012, k));
    for (let j = 0; j < 5; j++) herb.push(bump(smoothIco(0.09, 1), 0.04, 12, k * 5 + j).scale(0.7, 1.8, 0.7).translate(x + (j - 2) * 0.04, top - 0.62 - (j % 2) * 0.05, -3.0)); }
  g.add(merged(stringG, m('hair', { bias: -0.1 }))); g.add(merged(herb, m('green', { bias: -0.05 })));
  // shelves with flasks
  const sh = [], fl = [[], [], []], books = [];
  for (const y of [1.6, 2.5]) { sh.push(new THREE.BoxGeometry(5, 0.08, 0.5).translate(-2.5, y, -3.25)); for (let k = 0; k < 7; k++) { const x = -4.6 + k * 0.7 + r() * 0.2, s2 = 0.8 + r() * 0.5, kind = k % 3;
    const prof = kind === 0 ? [[0.0, 0], [0.12, 0.02], [0.14, 0.1], [0.1, 0.22], [0.04, 0.3], [0.045, 0.38], [0.0, 0.38]] : kind === 1 ? [[0.0, 0], [0.09, 0.0], [0.1, 0.22], [0.05, 0.28], [0.04, 0.36], [0.0, 0.36]] : [[0.0, 0], [0.13, 0.04], [0.15, 0.14], [0.08, 0.24], [0.035, 0.27], [0.035, 0.34], [0.0, 0.34]];
    fl[kind].push(lathe(prof, 12).scale(s2, s2, s2).translate(x, y + 0.04, -3.2)); }
    for (let k = 0; k < 5; k++) books.push(warp(new THREE.BoxGeometry(0.08, 0.32 + (k % 3) * 0.05, 0.24, 1, 2, 1), 0.01, 6, k).rotateZ(k === 4 ? 0.3 : 0).translate(-0.4 + k * 0.09, y + 0.2, -3.25)); }
  g.add(merged(books, m('red', { bias: -0.35 })));
  g.add(merged(sh, m('hair', { bias: 0.05 })));
  ['green', 'red', 'lav'].forEach((c, i) => g.add(merged(fl[i], m(c, { bias: 0.2, emit: i === 0 })) ));
  // stone table and candles
  const tab = [warp(new THREE.BoxGeometry(2.7, 0.12, 1.3, 6, 1, 3), 0.015, 3, 2).translate(3.2, 0.86, -0.8)]; for (const [x, z] of [[2.0, -1.3], [4.4, -1.3], [2.0, -0.3], [4.4, -0.3]]) tab.push(warp(new THREE.BoxGeometry(0.14, 0.8, 0.14, 1, 4, 1), 0.015, 4, x + z).translate(x, 0.4, z));
  g.add(merged(tab, m('hair', { bias: 0.08, stripe: { axis: [0, 0, 1], freq: 30, amt: 0.08 } })));
  const cand = []; for (const [x, z] of [[2.2, -1.1], [4.2, -0.6], [-3.5, -2.8]]) cand.push(new THREE.CylinderGeometry(0.05, 0.05, 0.25, 6).translate(x, 1.02, z));
  g.add(merged(cand, m('bone')));
  const flames = []; for (const [x, z] of [[2.2, -1.1], [4.2, -0.6], [-3.5, -2.8]]) flames.push(new THREE.ConeGeometry(0.04, 0.12, 5).translate(x, 1.21, z));
  g.add(merged(flames, m('gold', { emit: true, bias: 0.5, noRim: true })));
  // cauldron
  const caul = new THREE.Group(); caul.position.set(0, 0, 0); g.add(caul);
  caul.add(mesh(lathe([[0.2, 0.0], [0.75, 0.15], [0.95, 0.55], [0.9, 0.95], [0.8, 1.05], [0.86, 1.1]], 20), m('ink', { bias: 0.35 })));
  for (let k = 0; k < 3; k++) { const a = k / 3 * Math.PI * 2; caul.add(mesh(new THREE.CylinderGeometry(0.06, 0.04, 0.3, 6), m('ink', { bias: 0.3 }), Math.cos(a) * 0.55, 0.05, Math.sin(a) * 0.55)); }
  const liquid = mesh(new THREE.CircleGeometry(0.8, 20).rotateX(-Math.PI / 2), m('teal', { emit: true, bias: 0.3, noRim: true }), 0, 0.98, 0); caul.add(liquid);
  const bubbles = []; for (let i = 0; i < 8; i++) { const b = mesh(new THREE.SphereGeometry(0.07 + (i % 3) * 0.03, 8, 6), m('teal', { bias: 0.4, emit: true, noRim: true })); caul.add(b); bubbles.push(b); }
  const logs = []; for (let k = 0; k < 4; k++) logs.push(new THREE.CylinderGeometry(0.08, 0.08, 1.0, 6).rotateZ(Math.PI / 2).rotateY(k * 0.8).translate(0, -0.02, 0));
  caul.add(merged(logs, m('hair')));
  // the three labelled flasks (animated by the scene) and three priced flasks for the bill
  const big = ['green', 'red', 'lav'].map((c, i) => { const f = new THREE.Group();
    f.add(mesh(lathe([[0.0, -0.22], [0.12, -0.21], [0.22, -0.1], [0.23, 0.02], [0.16, 0.16], [0.07, 0.22], [0.06, 0.38], [0.075, 0.4], [0.0, 0.4]], 16), m(c, { bias: 0.15, emit: c !== 'red' })));
    f.add(mesh(lathe([[0.0, 0.38], [0.058, 0.38], [0.062, 0.47], [0.0, 0.48]], 10), m('hair', { bias: 0.1 })));
    f.add(mesh(new THREE.BoxGeometry(0.01, 0.12, 0.16).translate(0.225, -0.02, 0), m('bone', { bias: 0.1 })));
    g.add(f); return f; });
  return { root: g, caul, liquid, bubbles, big };
}

// ---------- micro: virus and cell (cutaways so the cargo shows) ----------
export function buildVirus() {
  const g = new THREE.Group(), shell = new THREE.Group(); g.add(shell);
  shell.add(mesh(new THREE.SphereGeometry(1, 16, 12, 0.4, Math.PI * 1.55), m('teal', { bias: 0.05 })));
  shell.add(mesh(new THREE.SphereGeometry(0.93, 16, 12, 0.4, Math.PI * 1.55), m('teal', { bias: -0.35 })));
  const sp = [], tips = [];
  for (let i = 0; i < 26; i++) { const y = 1 - 2 * (i + 0.5) / 26, rr = Math.sqrt(1 - y * y), a = i * 2.4, d = new THREE.Vector3(Math.cos(a) * rr, y, Math.sin(a) * rr);
    const ang = Math.atan2(d.z, d.x); let rel = ((-ang - 0.4) % (Math.PI * 2) + Math.PI * 2) % (Math.PI * 2); if (rel > Math.PI * 1.55) continue;
    const q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), d);
    sp.push(new THREE.CylinderGeometry(0.04, 0.05, 0.35, 5).translate(0, 1.15, 0).applyQuaternion(q)); tips.push(new THREE.SphereGeometry(0.09, 6, 5).translate(0, 1.35, 0).applyQuaternion(q)); }
  shell.add(merged(sp, m('teal', { bias: 0.2 }))); shell.add(merged(tips, m('gold', { bias: 0.1 })));
  const bad = mesh(new THREE.BoxGeometry(0.55, 0.55, 0.55), m('red', { bias: 0.1 })); g.add(bad);
  const gene = new THREE.Group(); g.add(gene);
  gene.add(mesh(new THREE.BoxGeometry(0.55, 0.55, 0.55), m('gold', { bias: 0.1 })));
  gene.add(mesh(taperTube(Array.from({ length: 12 }, (_, i) => [Math.cos(i * 1.2) * 0.12, -0.25 + i * 0.045, 0.3 + Math.sin(i * 1.2) * 0.02]), 0.025, 24, 4), m('bone', { bias: 0.3 })));
  return { root: g, bad, gene, shell };
}
export function buildCell() {
  const g = new THREE.Group();
  g.add(mesh(new THREE.SphereGeometry(6, 28, 18, 0.5, Math.PI * 1.5), m('red', { bias: 0.25 })));
  g.add(mesh(new THREE.SphereGeometry(5.85, 28, 18, 0.5, Math.PI * 1.5), m('skin', { bias: 0.2 })));
  const nuc = new THREE.Group(); nuc.position.set(-0.5, 0, -0.5); g.add(nuc);
  nuc.add(mesh(new THREE.SphereGeometry(2.2, 20, 14), m('lav', { bias: -0.05 })));
  const dots = []; const r = rnd(3); for (let i = 0; i < 30; i++) { const a = r() * 6.28, b = r() * 3.14, d = 2.25; dots.push(new THREE.SphereGeometry(0.12, 5, 4).translate(Math.cos(a) * Math.sin(b) * d, Math.cos(b) * d, Math.sin(a) * Math.sin(b) * d)); }
  nuc.add(merged(dots, m('lav', { bias: 0.3 })));
  const org = []; for (let i = 0; i < 14; i++) { const a = r() * 6.28, y = (r() - 0.5) * 6, d = 3.4 + r() * 1.6; org.push(new THREE.SphereGeometry(0.35, 8, 6).scale(1.6, 0.7, 1).translate(Math.cos(a) * d, y * 0.6, Math.sin(a) * d)); }
  g.add(merged(org, m('teal', { bias: -0.1 })));
  return { root: g, nuc };
}

// ---------- giant eye, cut in half ----------
export function buildEye() {
  // lens at +x, back at -x, the cut opens towards +z (camera side)
  const g = new THREE.Group(), cut = [2.57, Math.PI * 2 - 2.0];
  g.add(mesh(new THREE.SphereGeometry(2, 28, 20, ...cut), m('bone', { bias: 0.15 })));
  g.add(mesh(new THREE.SphereGeometry(1.92, 28, 20, ...cut), m('red', { bias: -0.15 })));                   // inside: the retina (sensors)
  // front: iris ring and lens
  g.add(mesh(new THREE.TorusGeometry(0.7, 0.12, 8, 24).rotateY(Math.PI / 2), m('gold', { bias: -0.05 }), 1.82, 0, 0));
  g.add(mesh(new THREE.SphereGeometry(0.6, 14, 10).scale(0.45, 1, 1), m('blue', { bias: 0.35 }), 1.45, 0, 0));
  // the mirror at the back (tapetum): a teal shell behind the retina
  const mirror = mesh(new THREE.SphereGeometry(1.86, 20, 14, Math.PI * 2 - 0.55, 1.1, Math.PI * 0.3, Math.PI * 0.4), m('teal', { emit: true, bias: 0.3, noRim: true }));
  g.add(mirror);
  // rods: little sensor sticks on the retina
  const rods = []; for (let i = 0; i < 40; i++) { const a = Math.PI * (0.97 + (i % 10) * 0.035), b = Math.PI * (0.3 + Math.floor(i / 10) * 0.12), d = 1.72;
    const p = new THREE.Vector3(Math.cos(a) * Math.sin(b) * d, Math.cos(b) * d, Math.sin(a) * Math.sin(b) * d); const q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), p.clone().normalize());
    rods.push(new THREE.CylinderGeometry(0.03, 0.03, 0.2, 4).applyQuaternion(q).translate(p.x, p.y, p.z)); }
  g.add(merged(rods, m('lav', { bias: 0.3 })));
  return { root: g, mirror };
}

// ---------- the track: brake pedal, heart, starting blocks, the 0.1 s wall ----------
export function buildTrack() {
  const g = new THREE.Group();
  g.add(mesh(new THREE.BoxGeometry(80, 0.2, 40), m('green', { bias: -0.2 }), 10, -0.11, 0));
  g.add(mesh(new THREE.BoxGeometry(70, 0.05, 6), m('red', { bias: -0.15 }), 10, 0.0, 0));
  const lines = []; for (const z of [-3, -1.5, 0, 1.5, 3]) lines.push(new THREE.BoxGeometry(70, 0.02, 0.06).translate(10, 0.035, z));
  lines.push(new THREE.BoxGeometry(0.12, 0.02, 6).translate(0.6, 0.035, 0));
  g.add(merged(lines, m('bone', { bias: 0.3 })));
  // stands in the back
  const st = []; for (let k = 0; k < 6; k++) st.push(new THREE.BoxGeometry(70, 0.5, 1.2).translate(10, 0.25 + k * 0.5, -9 - k * 1.2));
  g.add(merged(st, m('metal', { bias: -0.05 })));
  const heads = [], shirts = [[], [], [], []], hair = [], r = rnd(11);
  for (let k = 0; k < 6; k++) for (let i = 0; i < 70; i++) if (r() < 0.62) { const x = -24 + i + r() * 0.5, y = 0.5 + k * 0.5, z = -9 - k * 1.2, up = r() < 0.15 ? 0.15 : 0;
    shirts[Math.floor(r() * 4)].push(new THREE.CapsuleGeometry(0.17, 0.22, 3, 7).scale(1, 1, 0.75).translate(x, y + 0.32 + up, z));
    heads.push(new THREE.SphereGeometry(0.12, 8, 6).translate(x, y + 0.72 + up, z)); hair.push(new THREE.SphereGeometry(0.125, 8, 5, 0, Math.PI * 2, 0, Math.PI / 2).translate(x - 0.01, y + 0.74 + up, z));
    if (up) shirts[0].push(new THREE.CapsuleGeometry(0.04, 0.3, 2, 5).rotateZ(0.3).translate(x + 0.2, y + 0.85, z)); }
  ['red', 'blue', 'gold', 'teal'].forEach((c, i) => g.add(merged(shirts[i], m(c, { bias: -0.1 })))); g.add(merged(heads, m('skin', { bias: 0.0 }))); g.add(merged(hair, m('hair', { bias: 0.0 })));
  const lights = []; for (const x of [-15, 35]) lights.push(new THREE.CylinderGeometry(0.15, 0.2, 12, 6).translate(x, 6, -16), new THREE.BoxGeometry(3, 1.4, 0.4).translate(x, 12.4, -16));
  g.add(merged(lights, m('metal', { bias: 0.1 })));
  const lamps = []; for (const x of [-15, 35]) for (let k = 0; k < 4; k++) lamps.push(new THREE.BoxGeometry(0.5, 0.4, 0.1).translate(x - 1.05 + k * 0.7, 12.4, -15.75));
  g.add(merged(lamps, m('bone', { emit: true, bias: 0.6, noRim: true })));
  // starting blocks
  const blocks = new THREE.Group(); blocks.position.set(0.2, 0, 0); g.add(blocks);
  for (const z of [-0.14, 0.14]) blocks.add(mesh(new THREE.BoxGeometry(0.2, 0.18, 0.12).translate(0, 0.09, 0), m('metal', { bias: 0.2 }), -0.2 - (z > 0 ? 0.3 : 0), 0, z));
  blocks.add(mesh(new THREE.BoxGeometry(0.9, 0.04, 0.1), m('metal'), -0.4, 0.02, 0));
  // the red wall at the end of the reaction
  const wall = new THREE.Group(); wall.position.set(5.2, 0, 0); g.add(wall);
  wall.add(mesh(new THREE.BoxGeometry(0.4, 2.6, 4.6).translate(0, 1.3, 0), m('red', { bias: 0.0 })));
  const br = []; for (let y = 0; y < 5; y++) for (let k = 0; k < 4; k++) br.push(new THREE.BoxGeometry(0.42, 0.05, 1.1).translate(0, 0.5 + y * 0.5, -1.7 + k * 1.15 + (y % 2) * 0.3));
  wall.add(merged(br, m('red', { bias: -0.45 })));
  // brake pedal on a post (myostatin)
  const pedal = new THREE.Group(); pedal.position.set(-6.3, 0, -0.9); g.add(pedal);
  pedal.add(mesh(new THREE.BoxGeometry(0.9, 0.3, 0.7).translate(0, 0.15, 0), m('ink', { bias: 0.3 })));
  const arm = new THREE.Group(); arm.position.set(-0.3, 0.3, 0); pedal.add(arm);
  arm.add(mesh(new THREE.BoxGeometry(0.08, 0.7, 0.08).translate(0, 0.35, 0), m('metal', { bias: 0.1 })));
  arm.add(mesh(new THREE.BoxGeometry(0.12, 0.25, 0.4).translate(0.05, 0.72, 0), m('red', { bias: 0.2 })));
  // heart
  const heart = new THREE.Group(); heart.position.set(-12, 2.2, 0); g.add(heart);
  { const H = { mus: [], dark: [], fat: [], blue: [], art: [], cor: [] };
    H.mus.push(bump(sculpt(smoothIco(0.72, 4), v => { if (v.y < 0) { const k = -v.y / 0.72; v.x *= 1 - 0.5 * k; v.z *= 1 - 0.45 * k; v.y *= 1.55; v.x -= 0.28 * k * k; } else v.z *= 1.15; }), 0.035, 5, 2).rotateZ(0.25));
    H.dark.push(bump(smoothIco(0.34, 3), 0.05, 6, 3).translate(-0.18, 0.55, 0.38), bump(smoothIco(0.3, 3), 0.05, 6, 4).translate(-0.25, 0.5, -0.36));
    H.art.push(taperTube([[0.02, 0.45, 0.02], [0.1, 0.95, 0.06], [-0.05, 1.3, 0.1], [-0.42, 1.25, 0.12], [-0.6, 0.85, 0.1]], 0.15, 30, 10));
    for (let k = 0; k < 3; k++) H.art.push(taperTube([[-0.05 - k * 0.16, 1.3 - k * 0.02, 0.1], [-0.05 - k * 0.18, 1.55, 0.1 + (k - 1) * 0.05], [-0.04 - k * 0.2, 1.72, 0.1 + (k - 1) * 0.08]], u => 0.06 * (1 - u * 0.3), 8, 6));
    H.blue.push(taperTube([[0.25, 0.42, -0.12], [0.38, 0.85, -0.18], [0.28, 1.08, -0.42], [0.05, 1.12, -0.6]], 0.13, 20, 8), taperTube([[-0.38, 0.45, -0.32], [-0.42, 0.95, -0.36], [-0.4, 1.4, -0.34]], 0.11, 14, 8));
    H.cor.push(taperTube([[0.32, 0.42, 0.18], [0.55, 0.05, 0.3], [0.48, -0.45, 0.22], [0.2, -0.88, 0.08]], u => 0.03 * (1 - u * 0.6), 20, 5), taperTube([[0.1, 0.48, 0.5], [0.0, 0.1, 0.62], [-0.15, -0.35, 0.45], [-0.18, -0.7, 0.2]], u => 0.028 * (1 - u * 0.6), 20, 5));
    for (let k = 0; k < 7; k++) H.fat.push(bump(smoothIco(0.08 + (k % 3) * 0.02, 1), 0.03, 10, k).translate(0.1 + Math.sin(k * 1.7) * 0.3, 0.45 + (k % 2) * 0.06, Math.cos(k * 1.7) * 0.35));
    heart.add(merged(H.mus, m('red', { bias: 0.12, stripe: { axis: [0.3, 1, 0.2], freq: 22, amt: 0.07 } }))); heart.add(merged(H.dark, m('red', { bias: -0.2 }))); heart.add(merged(H.art, m('red', { bias: 0.25 })));
    heart.add(merged(H.blue, m('blue', { bias: -0.05 }))); heart.add(merged(H.cor, m('gold', { bias: -0.3 }))); heart.add(merged(H.fat, m('gold', { bias: 0.05 }))); }
  return { root: g, blocks, wall, pedal, pedalArm: arm, heart };
}

// ---------- staircase: four colored steps ----------
export const STEP_COLS = ['green', 'gold', 'teal', 'red'];
export function buildStairs() {
  const g = new THREE.Group();
  g.add(mesh(new THREE.BoxGeometry(30, 0.2, 20), m('ink', { bias: 0.25 }), 3, -0.1, 0));
  STEP_COLS.forEach((c, i) => { const h = 0.7 * (i + 1), blocks = [];
    for (let y = 0; y < h - 0.05; y += 0.35) for (let z = -1.5; z < 1.5; z += 0.75) blocks.push(warp(new THREE.BoxGeometry(1.58, 0.34, 0.73, 4, 2, 2), 0.035, 2.5, i * 50 + y * 9 + z).translate(i * 1.6, y + 0.17, z + 0.375));
    g.add(merged(blocks, m('metal', { bias: 0.04 - i * 0.02 })));
    g.add(mesh(warp(new THREE.BoxGeometry(1.64, 0.16, 3.04, 6, 1, 8), 0.025, 3, i), m(c, { bias: 0.12 }), i * 1.6, h - 0.08, 0));
    const moss = []; for (let k = 0; k < 4; k++) moss.push(bump(smoothIco(0.16, 2), 0.07, 8, i * 9 + k).scale(1.2, 0.35, 1).translate(i * 1.6 - 0.75, h - 0.05 - k * 0.3, -1.2 + k * 0.7)); g.add(merged(moss, m('green', { bias: -0.05 }))); });
  return g;
}
