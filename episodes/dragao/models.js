// Episode "dragao": an ORIGINAL giant winged dragon (dark scales, bone spikes and ribs, membrane wings, glowing teal eyes), a night city, the glowing scale.
import { THREE, ramp } from '../../common/materials.js';
import { mesh, lathe, taperTube, extrude, roundRect } from '../../common/geom.js';
import { protagonist } from '../../common/protagonist.js';
import { mergeGeometries } from 'three/examples/jsm/utils/BufferGeometryUtils.js';

const M = {};
const m = (k, o) => (M[k + JSON.stringify(o || {})] ||= ramp(k, o));
const sin = Math.sin, cos = Math.cos;
function rnd(seed) { let s = seed >>> 0; return () => { s = (s + 0x6D2B79F5) >>> 0; let t = s; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }

export const HERO = protagonist({ legScale: 0.86, armScale: 0.9 });
// ONE palette for both forms: copper scales with gold accents, ivory spikes/horns/claws, gold slit eyes, wine membranes
export const PAL = { scaleA: ['skin', -0.3], scaleB: ['skin', -0.22], gold: ['gold', -0.44], spike: ['bone', 0.1], memb: ['red', -0.6], vein: ['red', -0.8], belly: ['gold', -0.58] };
const pm = (k, d = 0, o = {}) => m(PAL[k][0], { bias: PAL[k][1] + d, ...o });

export const NSEG = 84;
// body radius along the length (u = 0 head end, 1 tail tip), metres at full size: thin long neck, compact chest, long whip tail
export const radiusAt = u => 0.7 + 3.0 * Math.pow(1 - u, 1.4) + 6 * Math.exp(-(((u - 0.3) / 0.075) ** 2));
const spike = (len, bend, w, d = 0) => mesh(taperTube([[0, 0, 0], [0, len * 0.55, -bend * 0.3], [0, len, -bend]], k => w * (1 - k * 0.92), 8, 4), pm('spike', d));

// one segment = unit-radius pieces, +z points towards the head
function segment(i) {
  const g = new THREE.Group(), u = (i + 1) / NSEG, r = radiusAt(u), sp = Math.min(1, 2.6 / r);   // spikes keep a fixed world size along the body
  g.add(mesh(new THREE.SphereGeometry(1, 16, 12).scale(1, 0.92, 1.5), pm(i % 2 ? 'scaleA' : 'scaleB')));
  g.add(mesh(new THREE.SphereGeometry(1, 12, 8).scale(0.7, 0.4, 1.3), pm('belly'), 0, -0.62, 0));                 // belly plates
  // gold-edged scale ridges along the flanks: the same copper/gold pattern as the hero's arms
  for (const sd of [-1, 1]) for (const [y, k] of [[0.45, 0.62], [-0.05, 0.9]]) g.add(mesh(new THREE.SphereGeometry(0.3, 8, 6).scale(0.5, 0.75, 1.5), pm(i % 2 ? 'gold' : 'scaleA', -0.04), sd * k, y, (i % 2) * 0.3 - 0.15));
  const ds = spike((i % 2 ? 1.2 : 1.9) * sp, 0.9 * sp, 0.26 * sp); ds.position.y = 0.85; g.add(ds);   // dorsal spikes
  if ((u < 0.2 || u > 0.4) && i % 2 === 0) for (const sd of [-1, 1]) { const ss = spike(1.3 * sp, 0.7 * sp, 0.2 * sp); ss.position.set(sd * 0.8, 0.3, 0); ss.rotation.z = -sd * 1.1; g.add(ss); }
  if (u > 0.2 && u < 0.4) for (const sd of [-1, 1]) g.add(mesh(taperTube([[sd * 0.35, 0.86, 0], [sd * 0.92, 0.35, 0.05], [sd * 0.95, -0.25, 0.1], [sd * 0.55, -0.78, 0.15]], k => 0.07, 12, 4), pm('spike', -0.12)));   // ribs
  return g;
}
// a bat-like wing: arm bones to a wrist, four long fingers, a billowed membrane with veins (v: material variant, so hero and dragon can fade separately)
export function buildWing(sd, v = 0, pal = null) {
  const M = { bone: pal?.bone || pm('scaleB', 0.06 + v), vein: pal?.vein || pm('vein', v), memb: pal?.memb || pm('memb', v), lead: pal?.memb || pm('memb', v + 0.05), claw: pal?.bone || pm('spike', 0.2 + v) };
  const g = new THREE.Group(), V = (x, y, z) => new THREE.Vector3(sd * x, y, z);
  const W = V(4.0, 4.2, 0.6), E = V(1.8, 2.6, 1.4), O = V(0, 0, 0), tips = [V(11.0, 5.6, -1.6), V(11.2, 2.6, -4.2), V(9.0, 0.2, -6.2), V(5.4, -0.8, -7.0)], back = V(0.7, -0.2, -5.0);
  const bone = (pts, r0, r1) => g.add(mesh(taperTube(pts.map(p => [p.x, p.y, p.z]), k => r0 + (r1 - r0) * k, 12, 5), M.bone));
  bone([O, E, W], 0.26, 0.17);
  for (const tp of tips) bone([W, W.clone().lerp(tp, 0.5).add(V(0, 0.25, 0)), tp], 0.15, 0.05);
  // membrane panels: a fan from the wrist (and from the shoulder for the inner panel), each a billowed grid -> smooth shading
  const pos = [], idx = [];
  const panel = (C0, A, Bp, bil) => {
    const n = new THREE.Vector3().subVectors(A, C0).cross(new THREE.Vector3().subVectors(Bp, C0)).normalize(); if (n.y < 0) n.negate();
    const base = pos.length / 3, NS = 6, NV = 6, L = A.distanceTo(Bp);
    for (let i = 0; i <= NS; i++) for (let j = 0; j <= NV; j++) {
      const s = i / NS, vv = j / NV, edge = A.clone().lerp(Bp, vv).lerp(C0, 0.22 * Math.sin(Math.PI * vv));   // scalloped trailing edge
      const p = C0.clone().lerp(edge, s).addScaledVector(n, -bil * L * 0.12 * Math.sin(Math.PI * vv) * Math.sin(Math.PI * s * 0.9));
      pos.push(p.x, p.y, p.z);
    }
    for (let i = 0; i < NS; i++) for (let j = 0; j < NV; j++) { const a = base + i * (NV + 1) + j; idx.push(a, a + NV + 1, a + 1, a + 1, a + NV + 1, a + NV + 2); }
    // two veins across the panel, following the billow
    for (const vv of [0.33, 0.67]) { const pts = []; for (let i = 0; i <= 6; i++) { const k = base + i * (NV + 1) + Math.round(vv * NV); pts.push([pos[k * 3], pos[k * 3 + 1], pos[k * 3 + 2]]); }
      g.add(mesh(taperTube(pts, k => 0.07 * (1 - k * 0.7), 10, 4), M.vein)); }
  };
  const chain = [...tips, back];
  for (let k = 0; k < chain.length - 1; k++) panel(W, chain[k], chain[k + 1], 1);
  panel(O, W, back, 0.6);
  const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); geo.setIndex(idx); geo.computeVertexNormals();
  g.add(mesh(geo, M.memb));
  const lead = new THREE.BufferGeometry(); lead.setAttribute('position', new THREE.Float32BufferAttribute([O, E, W, W, E, tips[0]].flatMap(p => [p.x, p.y, p.z]), 3)); lead.computeVertexNormals();
  g.add(mesh(lead, M.lead));
  for (const [p, rx] of [[W, -0.6], [tips[0], -1.6]]) { const c = mesh(new THREE.ConeGeometry(0.16, 0.9, 5), M.claw, p.x, p.y + 0.3, p.z + 0.2); c.rotation.x = rx; g.add(c); }
  return g;
}
// hind leg with a real knee (so it can buckle) and bone shards that burst out when it breaks
function leg(sd, front) {
  const g = new THREE.Group(), k = front ? 0.6 : 1, col = 'scaleB';
  const knee = new THREE.Group(), K = front ? [sd * 0.3, -0.9, 0.7] : [sd * 0.45, -1.2, 0.85];
  g.add(mesh(taperTube([[0, 0, 0], [sd * 0.25, -0.6, 0.5], K], u => 0.6 * k * (1 - u * 0.35), 12, 6), pm(col, -0.06)));
  knee.position.set(...K); g.add(knee);
  const shin = front ? [[0, 0, 0], [0.02, -0.5, 0.1], [0.04, -0.8, 0.25]] : [[0, 0, 0], [sd * 0.03, -0.8, -0.8], [sd * 0.05, -1.55, -0.45]];
  knee.add(mesh(new THREE.SphereGeometry(0.42 * k, 10, 8), pm(col, -0.1)));
  knee.add(mesh(taperTube(shin, u => 0.38 * k * (1 - u * 0.4), 12, 6), pm(col, -0.02)));
  const f = shin[shin.length - 1];
  for (let c = -1.5; c <= 1.5; c++) { const t = mesh(taperTube([[0, 0, 0], [c * 0.18, -0.2, 0.4], [c * 0.26, -0.45, 0.6]], u => 0.11 * k * (1 - u * 0.9), 8, 4), pm('spike', 0.15)); t.position.set(f[0] + c * 0.12, f[1], f[2]); knee.add(t); }
  const shards = new THREE.Group(); knee.add(shards);
  if (!front) for (let c = 0; c < 6; c++) { const sh = mesh(new THREE.ConeGeometry(0.09, 0.7, 4), pm('spike', 0.25), Math.cos(c * 1.1) * 0.45, -0.1 + Math.sin(c * 2.3) * 0.2, Math.sin(c * 1.1) * 0.45); sh.rotation.set(Math.sin(c) * 1.2, c, Math.cos(c * 1.7) * 1.4); shards.add(sh); }
  shards.visible = false;
  g.userData = { knee, shards };
  return g;
}
function head() {
  const g = new THREE.Group();
  g.add(mesh(new THREE.SphereGeometry(1, 18, 14).scale(0.85, 0.72, 1.15), pm('scaleB', 0.04)));                       // skull
  g.add(mesh(new THREE.SphereGeometry(1, 16, 10).scale(0.5, 0.36, 1.35), pm('scaleA', 0.06), 0, 0.05, 1.35));         // upper snout
  for (const sd of [-1, 1]) for (let k = 0; k < 4; k++) g.add(mesh(new THREE.SphereGeometry(0.16, 8, 6).scale(0.5, 0.6, 1.3), pm('gold', 0.02), sd * (0.42 - k * 0.02), 0.22, 1.9 - k * 0.32));   // gold scale row on the snout
  const jaw = new THREE.Group(); jaw.position.set(0, -0.3, 0.1); g.add(jaw); g.userData.jaw = jaw;
  jaw.add(mesh(new THREE.SphereGeometry(1, 16, 10).scale(0.46, 0.22, 1.35), pm('scaleA', -0.02), 0, -0.12, 1.15));
  g.add(mesh(new THREE.SphereGeometry(1, 12, 8).scale(0.4, 0.3, 1.0), m('red', { bias: -0.45 }), 0, -0.32, 1.1));    // throat
  for (const sd of [-1, 1]) {
    for (let k = 0; k < 8; k++) { const L = k < 2 ? 0.55 : 0.3 - k * 0.015;
      const up = mesh(new THREE.ConeGeometry(0.06, L, 4), pm('spike', 0.25), sd * (0.36 - k * 0.015), -0.18 - L / 2, 2.45 - k * 0.24); up.rotation.x = Math.PI; g.add(up);
      jaw.add(mesh(new THREE.ConeGeometry(0.055, L * 0.85, 4), pm('spike', 0.2), sd * (0.33 - k * 0.015), L * 0.42, 2.25 - k * 0.24)); }
    // gold slit eye — the same eye the hero gets
    g.add(mesh(new THREE.SphereGeometry(0.17, 10, 8).scale(0.6, 0.8, 1.1), m('gold', { bias: 0.35, emit: true }), sd * 0.62, 0.26, 0.82));
    g.add(mesh(new THREE.SphereGeometry(0.06, 6, 6).scale(0.5, 2.0, 0.6), m('ink'), sd * 0.72, 0.26, 0.86));
    g.add(mesh(taperTube([[sd * 0.4, 0.5, 1.15], [sd * 0.72, 0.5, 0.8], [sd * 0.8, 0.62, 0.3]], u => 0.11, 8, 4), pm('scaleA', -0.06)));
    for (const [y, z, L, w] of [[0.55, -0.2, 3.2, 0.26], [0.2, -0.5, 2.4, 0.2]]) g.add(mesh(taperTube([[sd * 0.5, y, z], [sd * 0.85, y + 0.25, z - L * 0.4], [sd * 0.95, y + 0.1, z - L * 0.75], [sd * 0.9, y + 0.7, z - L]], u => w * (1 - u * 0.88), 14, 5), pm('spike', -0.02)));
    for (let k = 0; k < 5; k++) { const c = spike(0.9 - k * 0.08, 0.6, 0.1); c.position.set(sd * (0.7 - k * 0.05), -0.25 - k * 0.04, 0.5 - k * 0.3); c.rotation.set(-0.9, 0, -sd * 1.4); g.add(c); }
    for (let k = 0; k < 4; k++) { const c = spike(0.6, 0.3, 0.07); c.position.set(sd * 0.36, -0.2, 1.9 - k * 0.38); c.rotation.set(0.2, 0, -sd * 1.7); jaw.add(c); }
  }
  for (let k = 0; k < 4; k++) { const c = spike(0.7 - k * 0.1, 0.5, 0.12); c.position.set(0, 0.42 + k * 0.03, 1.6 - k * 0.45); g.add(c); }
  return g;
}
export const LEG_SEG = 29;
export function buildDragon() {
  const root = new THREE.Group(), segs = [];
  for (let i = 0; i < NSEG; i++) { const s = segment(i); root.add(s); segs.push(s); }
  const wings = [], legs = [];
  for (const sd of [-1, 1]) {
    const w = buildWing(sd); const piv = new THREE.Group(); piv.position.set(sd * 0.55, 0.55, 0.1); piv.scale.setScalar(1.25); piv.add(w); segs[22].add(piv); wings.push(piv);
    const lb = leg(sd, false); lb.position.set(sd * 0.55, -0.4, 0); segs[LEG_SEG].add(lb); legs.push(lb);
    const lf = leg(sd, true); lf.position.set(sd * 0.55, -0.5, 0.2); segs[20].add(lf); legs.push(lf);
  }
  const h = head(); root.add(h);
  // contact shadow on the ground (scaled/positioned by the scene)
  const shadow = mesh(new THREE.CircleGeometry(1, 24).rotateX(-Math.PI / 2), m('ink', { bias: 0.02, noOutline: true }));
  return { root, segs, head: h, wings, legs, shadow };
}
// night city: a street grid, varied towers with real window grids, rooftop clutter, a far skyline and a big moon
export function buildCity() {
  const g = new THREE.Group(), r = rnd(31);
  const geo = { lit: [], warm: [], tv: [], wall: [], wall2: [], roof: [], street: [], line: [], walk: [], red: [], tile: [], trunk: [], leaf: [], person: [], pR: [], pT: [], pG: [], head: [] };
  const box = (k, w, h, d, x, y, z) => geo[k].push(new THREE.BoxGeometry(w, h, d).translate(x, y, z));
  const cyl = (k, r0, r1, h, x, y, z, n = 10) => geo[k].push(new THREE.CylinderGeometry(r0, r1, h, n).translate(x, y, z));
  // ground: asphalt, sidewalks, dashed lane lines (blocks 64 m, streets 16 m)
  g.add(mesh(new THREE.BoxGeometry(2400, 0.2, 2400), m('ink', { bias: 0.22 }), 0, -0.1, 0));
  const P = 80;
  for (let i = -6; i <= 6; i++) {
    const c = i * P - 8;   // street centre lines
    for (let k = -30; k < 30; k++) { const inP = (x, z) => x > -160 && x < 64 && z > -160 && z < 0; if (!inP(k * 10, c)) box('line', 4, 0.06, 0.35, k * 10, 0.02, c); if (!inP(c, k * 10)) box('line', 0.35, 0.06, 4, c, 0.02, k * 10); }
  }
  for (let i = -6; i < 6; i++) for (let j = -6; j < 6; j++) box('walk', P - 16, 0.04, P - 16, i * P + P / 2 - 8, 0.02, j * P + P / 2 - 8);
  // towers
  const facade = (w, h, d, x, z, y0) => {   // windows on the +z and +x faces (the camera side)
    for (let y = y0 + 4; y < y0 + h - 3; y += 3.6) {
      for (let wx = -w / 2 + 2.5; wx < w / 2 - 1.5; wx += 3.4) { const q = r(); if (q < 0.42) box(q < 0.05 ? 'tv' : q < 0.18 ? 'lit' : 'warm', 1.7, 2.1, 0.3, x + wx, y, z + d / 2 + 0.1); }
      for (let wz = -d / 2 + 2.5; wz < d / 2 - 1.5; wz += 3.4) { const q = r(); if (q < 0.38) box(q < 0.05 ? 'tv' : q < 0.16 ? 'lit' : 'warm', 0.3, 2.1, 1.7, x + w / 2 + 0.1, y, z + wz); }
    }
  };
  const roofStuff = (w, d, x, y, z) => {
    if (r() < 0.5) { const tx = x + (r() - 0.5) * w * 0.5, tz = z + (r() - 0.5) * d * 0.5;   // water tank on legs
      cyl('roof', 2.4, 2.4, 4, tx, y + 4.5, tz); geo.roof.push(new THREE.ConeGeometry(2.7, 1.6, 10).translate(tx, y + 7.3, tz)); for (const [a, b] of [[-1.6, -1.6], [1.6, -1.6], [-1.6, 1.6], [1.6, 1.6]]) box('roof', 0.3, 2.6, 0.3, tx + a, y + 1.3, tz + b); }
    for (let k = 0; k < 3; k++) if (r() < 0.6) box('roof', 2 + r() * 3, 1.2 + r(), 2 + r() * 2, x + (r() - 0.5) * w * 0.6, y + 0.8, z + (r() - 0.5) * d * 0.6);   // AC units
    if (r() < 0.35) { box('roof', 0.5, 14, 0.5, x, y + 7, z); geo.red.push(new THREE.SphereGeometry(0.9, 6, 5).translate(x, y + 14.5, z)); }   // antenna + red light
    box('roof', w + 0.6, 1.1, d + 0.6, x, y + 0.2, z);   // parapet
  };
  for (let i = -5; i < 5; i++) for (let j = -7; j < 0; j++) {
    const bx = i * P + P / 2 - 8, bz = j * P + P / 2 - 8;
    if (bx > -130 && bx < 80 && bz > -170) continue;   // the big plaza: the hero stands here and the dragon lands here (no buildings to clip)
    const n = r() < 0.5 ? 1 : 2;
    for (let q = 0; q < n; q++) {
      const w = n === 1 ? 34 + r() * 24 : 22 + r() * 10, d = 26 + r() * 28, x = bx + (n === 1 ? 0 : (q ? 15 : -15)), z = bz + (r() - 0.5) * 8;
      const near = Math.max(0, 1 - Math.hypot(bx + 25, bz + 80) / 330), far = -bz / 560, h = (12 + r() * r() * 170 * (0.6 + far)) * (1 - 0.72 * near) + 8, wall = r() < 0.66 ? 'wall' : 'wall2';
      const tiers = h > 90 && r() < 0.6 ? 2 + (r() < 0.4) : 1;
      let y = 0, ww = w, dd = d, hh = h / tiers;
      for (let k = 0; k < tiers; k++) {
        if (k === 0 && r() < 0.15 && h > 60) { cyl(wall, ww * 0.45, ww * 0.45, hh, x, y + hh / 2, z, 14); }
        else box(wall, ww, hh, dd, x, y + hh / 2, z);
        facade(ww, hh, dd, x, z, y);
        y += hh; if (k < tiers - 1) { box('roof', ww + 0.6, 1.1, dd + 0.6, x, y + 0.2, z); ww *= 0.72; dd *= 0.72; hh *= 0.85; }
      }
      roofStuff(ww, dd, x, y, z);
      box('warm', ww * 0.8, 3.2, 0.3, x, 2.2, z + dd / 2 + 0.15);   // lit lobby
    }
  }
  // the plaza: paving grid, trees and people around its edge (scale references)
  for (let x = -160; x < 64; x += 8) for (let z = -160; z < 0; z += 8) if (((x + z) / 8) % 2 === 0) box('tile', 7.6, 0.06, 7.6, x + 4, 0.05, z + 4);
  const tree = (x, z, h) => { if (x > 26 && x < 64 && z > -12) return; cyl('trunk', 0.25, 0.35, h * 0.45, x, h * 0.22, z, 6); geo.leaf.push(new THREE.IcosahedronGeometry(h * 0.32, 0).translate(x, h * 0.7, z)); geo.leaf.push(new THREE.IcosahedronGeometry(h * 0.24, 0).translate(x + h * 0.15, h * 0.88, z - h * 0.1)); };
  for (let k = 0; k < 28; k++) { const x = -156 + k * 8; tree(x, -156, 6 + r() * 2.5); if (Math.abs(x) > 22) tree(x, -4, 6 + r() * 2.5); }
  for (let k = 0; k < 19; k++) { tree(-156, -148 + k * 8, 6 + r() * 2.5); tree(60, -148 + k * 8, 6 + r() * 2.5); }
  const PC = ['person', 'pR', 'pT', 'pG'], person = (x, z) => { box(PC[(x * 7 + z * 3 & 0xff) % 4 | 0] || 'person', 0.42, 1.2, 0.3, x, 0.75, z); geo.head.push(new THREE.SphereGeometry(0.16, 6, 5).translate(x, 1.55, z)); };
  for (let k = 0; k < 140; k++) { const e = r() * 4 | 0, q = r(); const x = e < 2 ? -152 + q * 208 : e === 2 ? -152 : 56, z = e === 0 ? -152 : e === 1 ? -8 : -152 + q * 148; if (Math.hypot(x, z) < 14 || (x > 26 && x < 64 && z > -12) || (x > -18 && x < 6 && z > -14 && z < -2)) continue; person(x + (r() - 0.5) * 3, z + (r() - 0.5) * 3); }
  // far skyline ring
  for (let k = 0; k < 70; k++) { const x = -1000 + k * 29 + r() * 10, z = -780 - r() * 160, w = 18 + r() * 22, h = 40 + r() * r() * 240;
    box('wall2', w, h, 20, x, h / 2, z); for (let y = 8; y < h - 4; y += 9) if (r() < 0.55) box('warm', w * (0.3 + r() * 0.5), 1.6, 0.3, x + (r() - 0.5) * w * 0.3, y, z + 10.2); }
  const mats = { lit: m('gold', { bias: 0.3, noOutline: true }), warm: m('gold', { bias: -0.15, noOutline: true }), tv: m('teal', { bias: 0.1, noOutline: true }), wall: m('ink', { bias: 0.52 }), wall2: m('lav', { bias: -0.3 }), roof: m('lav', { bias: -0.05 }),
    street: m('ink', { bias: 0.3, noOutline: true }), line: m('gold', { bias: -0.25, noOutline: true }), walk: m('ink', { bias: 0.4 }), tile: m('ink', { bias: 0.33 }), trunk: m('hair', { bias: -0.2 }), leaf: m('teal', { bias: -0.62 }), person: m('lav', { bias: -0.2 }), pR: m('red', { bias: -0.3 }), pT: m('teal', { bias: -0.35 }), pG: m('gold', { bias: -0.3 }), head: m('skin', { bias: 0 }), red: m('red', { bias: 0.35, emit: true, noOutline: true }) };
  for (const k in geo) if (geo[k].length) g.add(mesh(mergeGeometries(geo[k].map(x => x.toNonIndexed ? x.toNonIndexed() : x)), mats[k]));
  // the moon, behind where the dragon hovers
  g.add(mesh(new THREE.SphereGeometry(58, 24, 16), m('bone', { bias: 0.5, emit: true, noOutline: true }), -330, 250, -640));
  for (const [x, y, rr] of [[-345, 262, 9], [-312, 236, 6], [-322, 270, 4]]) g.add(mesh(new THREE.SphereGeometry(rr, 10, 8), m('bone', { bias: 0.15, noOutline: true }), x + 4, y, -585));
  // street furniture around the hero: lamp posts, a bench, a hydrant, parked cars
  for (const [x, z] of [[-4.5, -4.5], [8.5, -4.5], [-3.5, 9], [21, -4.5]]) {
    g.add(mesh(new THREE.CylinderGeometry(0.07, 0.1, 5, 8), m('ink', { bias: 0.35 }), x, 2.5, z));
    g.add(mesh(taperTube([[0, 0, 0], [0.4, 0.25, 0], [0.9, 0.2, 0]], () => 0.06, 8, 5), m('ink', { bias: 0.35 }), x, 4.9, z));
    g.add(mesh(new THREE.SphereGeometry(0.22, 10, 8).scale(1.4, 0.6, 1.4), m('gold', { bias: 0.55, emit: true, noOutline: true }), x + 0.9, 4.95, z));
  }
  g.add(mesh(new THREE.BoxGeometry(1.6, 0.08, 0.45), m('hair', { bias: 0.1 }), 7, 0.48, -9.6)); g.add(mesh(new THREE.BoxGeometry(1.6, 0.4, 0.08), m('hair', { bias: 0.1 }), 7, 0.75, -9.85));
  for (const x of [6.35, 7.65]) g.add(mesh(new THREE.BoxGeometry(0.08, 0.45, 0.4), m('ink', { bias: 0.3 }), x, 0.24, -9.6));
  g.add(mesh(new THREE.CylinderGeometry(0.13, 0.15, 0.6, 10), m('red', { bias: -0.2 }), 9.5, 0.3, -3.0));
  const car = (x, z, c, rot) => { const cg = new THREE.Group(); cg.position.set(x, 0, z); cg.rotation.y = rot;
    cg.add(mesh(roundBox(4.2, 0.8, 1.8), m(c, { bias: -0.05 }), 0, 0.65, 0)); cg.add(mesh(roundBox(2.3, 0.65, 1.6), m(c, { bias: 0.08 }), -0.2, 1.35, 0));
    cg.add(mesh(new THREE.BoxGeometry(2.0, 0.45, 1.65), m('ink', { bias: 0.15 }), -0.2, 1.36, 0));
    for (const [a, b] of [[-1.3, -0.9], [1.3, -0.9], [-1.3, 0.9], [1.3, 0.9]]) cg.add(mesh(new THREE.CylinderGeometry(0.34, 0.34, 0.25, 10).rotateX(Math.PI / 2), m('ink', { bias: 0.05 }), a, 0.34, b));
    for (const b of [-0.6, 0.6]) { cg.add(mesh(new THREE.BoxGeometry(0.1, 0.18, 0.35), m('gold', { bias: 0.5, noOutline: true }), 2.1, 0.75, b)); cg.add(mesh(new THREE.BoxGeometry(0.1, 0.18, 0.35), m('red', { bias: 0.3, noOutline: true }), -2.1, 0.75, b)); }
    g.add(cg); };
  car(-9, 1.5, 'teal', 0); car(-14.5, 1.5, 'red', 0); car(12, 4.5, 'lav', Math.PI); car(24, 10, 'gold', Math.PI); car(-30, 4, 'bone', 0); car(95, 4, 'teal', 0); car(-55, 11, 'lav', Math.PI);
  // the avenue where the wide shot is filmed from: lamps, cars, people up close (scale against the dragon)
  for (let k = 0; k < 6; k++) { const x = 150 + k * 22, z = 215 + k * 2;
    g.add(mesh(new THREE.CylinderGeometry(0.1, 0.14, 7, 8), m('ink', { bias: 0.35 }), x, 3.5, z)); g.add(mesh(new THREE.SphereGeometry(0.3, 8, 6).scale(1.4, 0.6, 1.4), m('gold', { bias: 0.55, emit: true, noOutline: true }), x + 1, 6.9, z)); }
  car(205, 232, 'red', 0.3); car(228, 226, 'teal', 0.2); car(186, 236, 'gold', 0.25); car(248, 230, 'lav', 0.1);
  for (let k = 0; k < 16; k++) g.add(mesh(new THREE.BoxGeometry(0.45, 1.25, 0.3), m(['red', 'teal', 'gold', 'lav'][k % 4], { bias: -0.3 }), 196 + k * 3.1 + Math.sin(k) * 1.2, 0.75, 222 + Math.cos(k * 2) * 3));
  for (let k = 0; k < 16; k++) g.add(mesh(new THREE.SphereGeometry(0.17, 6, 5), m('skin', { bias: 0 }), 196 + k * 3.1 + Math.sin(k) * 1.2, 1.55, 222 + Math.cos(k * 2) * 3));
  return g;
}
const roundBox = (w, h, d) => new THREE.BoxGeometry(w, h, d, 2, 2, 2);
// the glowing scale on the ground
export function buildScale() {
  const g = new THREE.Group();
  const s = mesh(new THREE.ConeGeometry(0.07, 0.16, 5), m('teal', { bias: 0.4, emit: true })); s.rotation.z = Math.PI / 2.3; g.add(s);
  return g;
}

// ---- the hero's transformation parts (all start hidden; the scene scales them in over time) ----
const plateGeo = new THREE.SphereGeometry(0.02, 7, 5).scale(0.4, 1, 1.15);
export function addTransformParts(J) {
  const P = { plates: [], horns: [], crest: [], tail: [] };
  // scales: rings around each limb, timed by distance from the fingertips (spread up the arm, to the neck and face)
  const limbs = [['handR', 0.0, 0.1, 0.034, 0], ['elR', 0.0, 0.26, 0.04, 0.1], ['shR', 0.04, 0.29, 0.052, 0.36], ['handL', 0.0, 0.1, 0.034, 0.12], ['elL', 0.0, 0.26, 0.04, 0.22], ['shL', 0.04, 0.29, 0.052, 0.48]];
  for (const [jn, y0, len, r, d0] of limbs) for (let y = y0; y < len; y += 0.024) for (let a = 0, k = 0; a < Math.PI * 2; a += Math.PI / 5, k++) {
    const pl = mesh(plateGeo, m(k % 2 ? 'skin' : 'gold', { bias: k % 2 ? -0.32 : -0.42 }), Math.cos(a + y * 20) * r, -y, Math.sin(a + y * 20) * r);
    pl.rotation.y = -(a + y * 20); pl.rotation.z = 0.35; pl.userData.t = d0 + (jn.startsWith('hand') ? len - y : y) * 0.9; pl.visible = false; J[jn].add(pl); P.plates.push(pl);
  }
  for (let i = 0; i < 26; i++) { const a = (i / 26) * Math.PI * 2; const pl = mesh(plateGeo, m(i % 2 ? 'skin' : 'gold', { bias: i % 2 ? -0.32 : -0.42 }), Math.cos(a) * 0.05, -0.005 + (i % 3) * 0.012, Math.sin(a) * 0.05); pl.scale.set(1, 0.7, 1); pl.rotation.y = -a; pl.userData.t = 0.62 + (i % 3) * 0.04; pl.visible = false; J.neck.add(pl); P.plates.push(pl); }
  // reptile eyes: a gold iris with a vertical slit pupil grows over each eye
  P.eyes = [];
  for (const z of [-1, 1]) { const e = new THREE.Group(); e.position.set(0.0865 + 0.0101, 0.097, z * 0.04); J.head.add(e);
    e.add(mesh(new THREE.CircleGeometry(0.0168, 16).scale(1, 1.12, 1).rotateY(Math.PI / 2), m('gold', { bias: 0.35 })));
    e.add(mesh(new THREE.CircleGeometry(0.0172, 16).scale(1, 1.12, 1).rotateY(Math.PI / 2), m('red', { bias: 0.1 }), -0.0002, 0, 0));
    e.add(mesh(new THREE.CircleGeometry(0.01, 12).scale(0.28, 1.5, 1).rotateY(Math.PI / 2), m('ink'), 0.0005, 0, 0));
    e.scale.setScalar(0.001); P.eyes.push(e); }
  // one pair of horns
  for (const z of [-1, 1]) { const h = new THREE.Group(); h.position.set(0.0, 0.225, z * 0.06); h.rotation.set(z * 0.3, 0, 0.1); J.head.add(h);
    h.add(mesh(taperTube([[0, 0, 0], [-0.01, 0.06, 0], [-0.045, 0.12, 0], [-0.04, 0.16, 0]], u => 0.016 * (1 - u * 0.85), 10, 5), m('bone', { bias: 0.11 })));   // ivory, swept back like the dragon's
    h.scale.setScalar(0.001); P.horns.push(h); }
  // ivory spikes down the back
  for (let i = 0; i < 6; i++) { const c = mesh(new THREE.ConeGeometry(0.02, 0.07, 4).translate(0, 0.035, 0), m('bone', { bias: 0.11 }), -0.115 + i * 0.004, 0.44 - i * 0.075, 0); c.rotation.z = 1.25; c.scale.setScalar(0.001); J.spine.add(c); P.crest.push(c); }
  // tail: nested segments from the base of the spine, covered in the same plates as the arms
  const root = new THREE.Group(); root.position.set(-0.125, 0.02, 0); root.rotation.z = 2.05; J.hips.add(root); let parent = root;
  for (let i = 0; i < 14; i++) { const r = 0.07 * (1 - i / 15) + 0.01, sg = new THREE.Group(); sg.position.y = i ? 0.09 : 0; parent.add(sg);
    sg.add(mesh(new THREE.SphereGeometry(r, 10, 8).scale(1, 1.5, 1).translate(0, 0.045, 0), m('skin', { bias: -0.36 })));
    for (const y of [0.02, 0.065]) for (let a = 0, k = 0; a < Math.PI * 2; a += Math.PI / 4, k++) { const pl = mesh(plateGeo, m(k % 2 ? 'skin' : 'gold', { bias: k % 2 ? -0.32 : -0.42 }), Math.cos(a + y * 30) * r * 0.92, y, Math.sin(a + y * 30) * r * 0.92); pl.rotation.y = -(a + y * 30); pl.scale.setScalar(r / 0.045); sg.add(pl); }
    if (i % 2 === 0) { const c = mesh(new THREE.ConeGeometry(r * 0.4, r * 1.5, 4), m('bone', { bias: 0.11 }), -r * 0.95, 0.05, 0); c.rotation.z = 1.3; sg.add(c); }
    P.tail.push(sg); parent = sg; }
  // wings from the shoulder blades (same design as the dragon's, tiny)
  P.wings = [];
  for (const z of [-1, 1]) { const w = buildWing(z > 0 ? -1 : 1, 0.01); const piv = new THREE.Group(); piv.position.set(-0.1, 0.4, z * 0.07); piv.rotation.y = Math.PI / 2; piv.add(w); piv.scale.setScalar(0.001); J.spine.add(piv); P.wings.push(piv); }
  // contact shadow
  P.tailRoot = root;
  return P;
}

// ---- explanation props ----
// square-cube demo: a 1 m cube and a 10 m cube that fills layer by layer (each layer = 100 unit cubes, grid drawn on it)
export function buildCubes() {
  const g = new THREE.Group(), grid = (w, h, d, n) => { const gs = [];
    for (let k = 1; k < n; k++) { gs.push(new THREE.BoxGeometry(0.06, h + 0.02, d + 0.02).translate(-w / 2 + k * w / n, 0, 0)); gs.push(new THREE.BoxGeometry(w + 0.02, h + 0.02, 0.06).translate(0, 0, -d / 2 + k * d / n)); }
    return mergeGeometries(gs); };
  const small = new THREE.Group(); small.add(mesh(new THREE.BoxGeometry(1, 1, 1), m('gold', { bias: -0.1 }))); small.position.set(0, 0.5, 0); g.add(small);
  const big = new THREE.Group(); big.position.set(8, 0, -2); g.add(big); const layers = [];
  for (let k = 0; k < 10; k++) { const L = new THREE.Group(); L.position.y = k + 0.5;
    L.add(mesh(new THREE.BoxGeometry(10, 0.96, 10), m(k % 2 ? 'gold' : 'gold', { bias: k % 2 ? -0.18 : -0.26 })));
    L.add(mesh(grid(10, 0.96, 10, 10), m('gold', { bias: -0.55 })));
    L.visible = false; big.add(L); layers.push(L); }
  // the front face: a 10 x 10 grid outline that appears first (the AREA)
  const face = new THREE.Group(); face.position.set(0, 5, 5.05); big.add(face);
  for (let k = 0; k <= 10; k++) { face.add(mesh(new THREE.BoxGeometry(0.1, 10, 0.1), m('teal', { bias: 0.3, emit: true, noOutline: true }), -5 + k, 0, 0)); face.add(mesh(new THREE.BoxGeometry(10, 0.1, 0.1), m('teal', { bias: 0.3, emit: true, noOutline: true }), 0, -5 + k, 0)); }
  face.visible = false;
  return { root: g, small, big, layers, face };
}
// a leg bone under load: ivory shaft with knobby ends, a weight block, crack lines
export function buildBoneTest() {
  const g = new THREE.Group(), ivory = m('bone', { bias: 0.15 });
  const bone = new THREE.Group(); g.add(bone);
  bone.add(mesh(new THREE.CylinderGeometry(0.32, 0.36, 3.2, 14), ivory, 0, 1.9, 0));
  for (const [y, s] of [[0.35, 1], [3.45, 1.1]]) for (const x of [-0.25, 0.25]) bone.add(mesh(new THREE.SphereGeometry(0.42 * s, 12, 10), ivory, x, y, 0));
  const base = mesh(new THREE.BoxGeometry(2.4, 0.3, 2.4), m('metal', { bias: -0.1 }), 0, 0.0, 0); g.add(base);
  const block = new THREE.Group(); g.add(block);
  block.add(mesh(new THREE.BoxGeometry(2.6, 1.2, 2.6), m('metal', { bias: -0.35 })));
  block.add(mesh(new THREE.BoxGeometry(2.7, 0.2, 2.7), m('red', { bias: -0.1 }), 0, 0.35, 0));
  const cracks = new THREE.Group(); bone.add(cracks);
  for (let i = 0; i < 7; i++) { const c = mesh(new THREE.BoxGeometry(0.05, 0.5, 0.06), m('ink', { bias: 0 }), Math.cos(i * 0.9) * 0.36, 1.4 + i * 0.12 + Math.sin(i * 3) * 0.15, Math.sin(i * 0.9) * 0.36); c.rotation.set(0, -i * 0.9, (i % 2 ? 0.7 : -0.6)); cracks.add(c); }
  cracks.visible = false;
  const shards = new THREE.Group(); bone.add(shards);
  for (let i = 0; i < 9; i++) { const sh = mesh(new THREE.ConeGeometry(0.07, 0.4, 4), ivory, 0, 1.9, 0); sh.userData.dir = new THREE.Vector3(Math.cos(i * 0.7), 0.4 + Math.sin(i * 2.1) * 0.5, Math.sin(i * 0.7)); shards.add(sh); }
  shards.visible = false;
  return { root: g, bone, block, cracks, shards };
}
// the largest real flyer, to scale: ~11 m wingspan, long beak, crest (pale, so it reads as a different animal)
export function buildPtero() {
  const g = new THREE.Group(), body = m('bone', { bias: 0.0 }), dark = m('lav', { bias: 0.25 });
  g.add(mesh(new THREE.SphereGeometry(0.5, 10, 8).scale(0.8, 0.7, 2.0), body));
  g.add(mesh(taperTube([[0, 0.3, 0.8], [0, 1.3, 1.8], [0, 1.6, 2.4]], u => 0.18 * (1 - u * 0.3), 10, 5), body));   // long neck
  const hd = new THREE.Group(); hd.position.set(0, 1.6, 2.5); g.add(hd);
  hd.add(mesh(new THREE.ConeGeometry(0.16, 2.2, 6).rotateX(Math.PI / 2).translate(0, 0, 1.1), m('bone', { bias: 0.05 })));   // beak
  hd.add(mesh(new THREE.ConeGeometry(0.12, 1.3, 4).rotateX(-Math.PI / 2 + 0.5).translate(0, 0.3, -0.6), m('red', { bias: 0 })));   // crest
  const wings = [];
  for (const sd of [-1, 1]) { const w = buildWing(sd, 0, { bone: body, memb: dark, vein: m('lav', { bias: -0.3 }) }); const piv = new THREE.Group(); piv.position.set(sd * 0.3, 0.2, 0.4); piv.scale.setScalar(0.48); piv.add(w); g.add(piv); wings.push(piv); }
  g.userData.wings = wings;
  return g;
}
