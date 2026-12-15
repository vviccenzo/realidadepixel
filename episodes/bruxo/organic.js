// Organic modelling helpers: 3D value noise, a noise warp that keeps seams closed, and builders for
// bark trunks, pine tiers, leafy canopies, rocks, grass blades, mushrooms and drooping vines.
import { THREE } from '../../common/materials.js';
import { taperTube, lathe } from '../../common/geom.js';
import { mergeVertices } from 'three/examples/jsm/utils/BufferGeometryUtils.js';
export const smoothIco = (r, d = 2) => { const g = new THREE.IcosahedronGeometry(r, d); g.deleteAttribute('uv'); g.deleteAttribute('normal'); return mergeVertices(g); };

const fract = x => x - Math.floor(x);
const h3 = (i, j, k, s) => fract(Math.sin(i * 127.1 + j * 311.7 + k * 74.7 + s * 19.19) * 43758.5453);
const fade = t => t * t * (3 - 2 * t);
export function vnoise(x, y, z, s = 0) {
  const i = Math.floor(x), j = Math.floor(y), k = Math.floor(z), u = fade(x - i), v = fade(y - j), w = fade(z - k);
  const L = (a, b, t) => a + (b - a) * t;
  return L(L(L(h3(i, j, k, s), h3(i + 1, j, k, s), u), L(h3(i, j + 1, k, s), h3(i + 1, j + 1, k, s), u), v),
           L(L(h3(i, j, k + 1, s), h3(i + 1, j, k + 1, s), u), L(h3(i, j + 1, k + 1, s), h3(i + 1, j + 1, k + 1, s), u), v), w);
}
export const fbm = (x, y, z, s = 0, oct = 3) => { let a = 0, f = 1, amp = 0.5, n = 0; for (let o = 0; o < oct; o++) { a += amp * vnoise(x * f, y * f, z * f, s + o * 7); n += amp; f *= 2.03; amp *= 0.5; } return a / n; };
// move every vertex by a noise vector field of its position: shared positions move together, so seams stay closed
export function warp(geo, amp, freq, seed = 0, oct = 3) {
  const p = geo.attributes.position;
  for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i), X = x * freq, Y = y * freq, Z = z * freq;
    p.setXYZ(i, x + (fbm(X, Y, Z, seed, oct) - 0.5) * 2 * amp, y + (fbm(X, Y, Z, seed + 31, oct) - 0.5) * 2 * amp, z + (fbm(X, Y, Z, seed + 67, oct) - 0.5) * 2 * amp); }
  geo.computeVertexNormals(); return geo;
}
// push vertices out/in along their direction from the centre (lumpy blobs)
export function bump(geo, amp, freq, seed = 0) {
  const p = geo.attributes.position, v = new THREE.Vector3();
  for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i); const n = fbm(v.x * freq, v.y * freq, v.z * freq, seed) - 0.5; const l = v.length() || 1; v.multiplyScalar(1 + n * 2 * amp / l); p.setXYZ(i, v.x, v.y, v.z); }
  geo.computeVertexNormals(); return geo;
}
// deform a unit sphere with a function f(v) -> v (in place)
export function sculpt(geo, f) { const p = geo.attributes.position, v = new THREE.Vector3(); for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i); f(v); p.setXYZ(i, v.x, v.y, v.z); } geo.computeVertexNormals(); return geo; }

export function rnd(seed) { let s = seed >>> 0; return () => { s = (s + 0x6D2B79F5) >>> 0; let t = s; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }

// a bent, flared trunk with roots
export function trunk(h, r, seed, lean = 0.3) {
  const R = rnd(seed), pts = [], n = 7, dx = (R() - 0.5) * lean, dz = (R() - 0.5) * lean;
  for (let i = 0; i <= n; i++) { const u = i / n; pts.push([dx * u * u * h * 0.3 + Math.sin(u * 5 + seed) * 0.08, u * h, dz * u * u * h * 0.3 + Math.cos(u * 4 + seed) * 0.08]); }
  const g = [warp(taperTube(pts, u => r * (1 + 1.1 * Math.max(0, 0.18 - u) / 0.18) * (1 - 0.55 * u), 20, 8), r * 0.25, 3, seed)];
  for (let k = 0; k < 5; k++) { const a = k / 5 * 6.28 + R(), L = r * (2.6 + R() * 1.6); g.push(taperTube([[Math.cos(a) * r * 0.5, h * 0.06, Math.sin(a) * r * 0.5], [Math.cos(a) * L * 0.6, 0.12, Math.sin(a) * L * 0.6], [Math.cos(a + 0.2) * L, -0.05, Math.sin(a + 0.2) * L]], u => r * 0.45 * (1 - u * 0.8), 8, 5)); }
  return g;
}
export function branch(from, dir, len, r, seed) {
  const R = rnd(seed), pts = []; for (let i = 0; i <= 4; i++) { const u = i / 4; pts.push([from[0] + dir[0] * len * u + (R() - 0.5) * 0.2, from[1] + dir[1] * len * u + Math.sin(u * 3) * 0.15, from[2] + dir[2] * len * u + (R() - 0.5) * 0.2]); }
  return taperTube(pts, u => r * (1 - u * 0.8), 10, 5);
}
// one drooping, ragged pine tier (star-shaped skirt)
export function pineTier(r, h, seed) {
  const g = new THREE.ConeGeometry(r, h, 14, 3), p = g.attributes.position;
  for (let i = 0; i < p.count; i++) { let x = p.getX(i), y = p.getY(i), z = p.getZ(i); const rr = Math.hypot(x, z); if (rr < 1e-4) continue;
    const a = Math.atan2(z, x), k = 1 + 0.32 * Math.sin(a * 7 + seed) + 0.12 * Math.sin(a * 13 + seed * 2), droop = (rr / r) ** 2 * h * 0.35;
    p.setXYZ(i, x * k, y - droop * k, z * k); }
  g.computeVertexNormals(); return warp(g, r * 0.1, 2.2, seed, 2);
}
// a leafy lump (several bumpy spheres)
export function canopy(cx, cy, cz, r, seed, n = 7) {
  const R = rnd(seed), out = [];
  for (let i = 0; i < n; i++) { const a = R() * 6.28, d = R() * r * 0.7, rr = r * (0.45 + R() * 0.35);
    out.push(bump(smoothIco(rr, 2), rr * 0.35, 2.4 / rr * 0.5, seed + i).translate(cx + Math.cos(a) * d, cy + (R() - 0.3) * r * 0.6, cz + Math.sin(a) * d)); }
  return out;
}
export function rock(r, seed, flat = 0.6) { return bump(smoothIco(r, 2), r * 0.35, 1.6 / r, seed).scale(1, flat, 0.85 + 0.3 * rnd(seed)()); }
// grass: curved, tapered blades in a clump (a single BufferGeometry)
export function grassClump(x0, z0, n, hgt, seed) {
  const R = rnd(seed), pos = [];
  for (let b = 0; b < n; b++) { const a = R() * 6.28, h = hgt * (0.6 + R() * 0.6), bend = 0.15 + R() * 0.35, w = 0.025 + R() * 0.015, ox = x0 + (R() - 0.5) * 0.25, oz = z0 + (R() - 0.5) * 0.25, ca = Math.cos(a), sa = Math.sin(a);
    const P = []; for (let k = 0; k <= 3; k++) { const u = k / 3, off = bend * u * u * h, ww = w * (1 - u); P.push([ox + ca * off - sa * ww, u * h, oz + sa * off + ca * ww], [ox + ca * off + sa * ww, u * h, oz + sa * off - ca * ww]); }
    for (let k = 0; k < 3; k++) { const [a1, b1] = [P[k * 2], P[k * 2 + 1]], [a2, b2] = [P[k * 2 + 2], P[k * 2 + 3]]; pos.push(...a1, ...b1, ...a2, ...b1, ...b2, ...a2); } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.computeVertexNormals(); return g;
}
export function mushroom(x, y, z, s, seed) {
  const R = rnd(seed), tilt = (R() - 0.5) * 0.4;
  return [taperTube([[x, y, z], [x + tilt * s * 0.3, y + s * 0.5, z], [x + tilt * s * 0.5, y + s, z]], u => s * 0.12 * (1 - u * 0.3), 6, 5),
    lathe([[0.0, 0.18], [0.3, 0.16], [0.5, 0.06], [0.55, -0.02], [0.4, 0.0], [0.05, 0.0]], 12).scale(s, s, s).translate(x + tilt * s * 0.5, y + s * 0.95, z)];
}
export function vine(from, len, r, seed) { const R = rnd(seed), pts = []; for (let i = 0; i <= 5; i++) { const u = i / 5; pts.push([from[0] + Math.sin(u * 4 + seed) * 0.05 + (R() - 0.5) * 0.03, from[1] - u * len, from[2] + Math.cos(u * 3 + seed) * 0.05]); } return taperTube(pts, u => r * (1 - u * 0.7), 10, 4); }
