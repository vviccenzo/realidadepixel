// Geometry helpers: lathes, tapered tubes, extrusions, gears, coils, bearings, fins, screws.
import { THREE, ramp } from './materials.js';
const V3 = (...a) => new THREE.Vector3(...a);

export function mesh(geo, mat, x = 0, y = 0, z = 0) { const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); return m; }
export function group(...children) { const g = new THREE.Group(); children.forEach(c => c && g.add(c)); return g; }

// lathe from [radius, y] pairs, optional elliptical squash (sx, sz)
export function lathe(profile, segs = 14, sx = 1, sz = 1, phi0 = 0, phiL = Math.PI * 2) {
  const g = new THREE.LatheGeometry(profile.map(([r, y]) => new THREE.Vector2(Math.max(r, 0.0001), y)), segs, phi0, phiL);
  if (sx !== 1 || sz !== 1) g.scale(sx, 1, sz);
  g.computeVertexNormals();
  return g;
}
// smooth limb profile from control radii along length (y goes 0 -> -len)
export function limbProfile(len, radii, steps = 10) {
  const pts = [[0, 0.0]];
  for (let i = 0; i <= steps; i++) {
    const u = i / steps, f = u * (radii.length - 1), k = Math.min(Math.floor(f), radii.length - 2), w = f - k;
    const r = radii[k] * (1 - w) + radii[k + 1] * w;
    pts.push([r, -u * len]);
  }
  pts.push([0, -len]);
  return pts;
}
// tube along points with radius function r(u)
export function taperTube(points, rFn, tubular = 24, radial = 6, closed = false) {
  const curve = new THREE.CatmullRomCurve3(points.map(p => (p.isVector3 ? p : V3(...p))), closed);
  const g = new THREE.TubeGeometry(curve, tubular, 1, radial, closed);
  const pos = g.attributes.position, fr = curve.computeFrenetFrames(tubular, closed);
  for (let i = 0; i <= tubular; i++) {
    const u = i / tubular, c = curve.getPointAt(u), r = typeof rFn === 'function' ? rFn(u) : rFn;
    for (let j = 0; j <= radial; j++) {
      const k = i * (radial + 1) + j, v = V3(pos.getX(k), pos.getY(k), pos.getZ(k)).sub(c);
      v.multiplyScalar(r); pos.setXYZ(k, c.x + v.x, c.y + v.y, c.z + v.z);
    }
  }
  g.computeVertexNormals();
  g.userData.curve = curve;
  return g;
}
export const tube = (points, r, tubular = 24, radial = 6, closed = false) => taperTube(points, r, tubular, radial, closed);
// extrude a 2D outline [[x,y]...] with bevel; depth along +z, centred
export function extrude(outline, depth, bevel = 0.004, holes = []) {
  const sh = new THREE.Shape(outline.map(([x, y]) => new THREE.Vector2(x, y)));
  for (const h of holes) sh.holes.push(new THREE.Path(h.map(([x, y]) => new THREE.Vector2(x, y))));
  const g = new THREE.ExtrudeGeometry(sh, { depth, bevelEnabled: bevel > 0, bevelThickness: bevel, bevelSize: bevel, bevelSegments: 1, curveSegments: 10 });
  g.translate(0, 0, -depth / 2);
  g.computeVertexNormals();
  return g;
}
export const roundRect = (w, h, r, n = 3) => {
  const pts = [], c = [[w / 2 - r, h / 2 - r, 0], [-w / 2 + r, h / 2 - r, Math.PI / 2], [-w / 2 + r, -h / 2 + r, Math.PI], [w / 2 - r, -h / 2 + r, Math.PI * 1.5]];
  for (const [cx, cy, a0] of c) for (let i = 0; i <= n; i++) { const a = a0 + (Math.PI / 2) * i / n; pts.push([cx + Math.cos(a) * r, cy + Math.sin(a) * r]); }
  return pts;
};
export const circle = (r, n = 16, cx = 0, cy = 0) => Array.from({ length: n }, (_, i) => [cx + Math.cos(i / n * Math.PI * 2) * r, cy + Math.sin(i / n * Math.PI * 2) * r]);
// gear: real teeth, bore with keyway; axis = z
export function gear(teeth, rRoot, rTip, depth, bore = rRoot * 0.3) {
  const pts = [];
  for (let i = 0; i < teeth; i++) {
    const a = i / teeth * Math.PI * 2, s = Math.PI * 2 / teeth;
    pts.push([Math.cos(a) * rRoot, Math.sin(a) * rRoot], [Math.cos(a + s * 0.18) * rTip, Math.sin(a + s * 0.18) * rTip],
      [Math.cos(a + s * 0.42) * rTip, Math.sin(a + s * 0.42) * rTip], [Math.cos(a + s * 0.6) * rRoot, Math.sin(a + s * 0.6) * rRoot]);
  }
  const hole = circle(bore, 12).concat([]); // keyway notch
  hole.splice(0, 1, [bore * 1.35, -bore * 0.25], [bore * 1.35, bore * 0.25]);
  return extrude(pts, depth, depth * 0.12, [hole.reverse()]);
}
// helical coil of wire around axis y
export function coil(r, len, turns, wire, y0 = 0) {
  const pts = [];
  const n = Math.max(24, turns * 10);
  for (let i = 0; i <= n; i++) { const u = i / n, a = u * turns * Math.PI * 2; pts.push(V3(Math.cos(a) * r, y0 + u * len, Math.sin(a) * r)); }
  return taperTube(pts, wire, n, 5);
}
// ball bearing (axis y): outer race, inner race, balls, cage
export function bearing(rIn, rOut, w, nBalls, mats) {
  const g = new THREE.Group();
  const mid = (rIn + rOut) / 2, gap = (rOut - rIn) * 0.22;
  g.add(mesh(lathe([[rOut, -w / 2], [rOut, w / 2], [mid + gap, w / 2], [mid + gap * 0.6, 0], [mid + gap, -w / 2]], 22), mats.race));
  g.add(mesh(lathe([[mid - gap, -w / 2], [mid - gap * 0.6, 0], [mid - gap, w / 2], [rIn, w / 2], [rIn, -w / 2]], 22), mats.race));
  for (let i = 0; i < nBalls; i++) { const a = i / nBalls * Math.PI * 2; g.add(mesh(new THREE.SphereGeometry(gap * 1.25, 7, 5), mats.ball, Math.cos(a) * mid, 0, Math.sin(a) * mid)); }
  g.add(mesh(lathe([[mid - gap * 0.3, -w * 0.18], [mid + gap * 0.3, -w * 0.18], [mid + gap * 0.3, w * 0.18], [mid - gap * 0.3, w * 0.18]], 22), mats.cage));
  return g;
}
// screw head with slot (tiny sub-detail), axis = +y
export function screw(r, mat) {
  const g = new THREE.Group();
  g.add(mesh(lathe([[r, 0], [r, r * 0.5], [r * 0.7, r * 0.8], [0, r * 0.85]], 8), mat));
  g.add(mesh(new THREE.BoxGeometry(r * 1.6, r * 0.25, r * 0.3), ramp('ink', { noRim: true }), 0, r * 0.82, 0));
  return g;
}
// row of heat-sink fins along x
export function fins(n, w, h, t, gap, mat) {
  const g = new THREE.Group();
  for (let i = 0; i < n; i++) g.add(mesh(extrude(roundRect(w, h, Math.min(w, h) * 0.12, 1), t, t * 0.2), mat, 0, 0, (i - (n - 1) / 2) * gap));
  return g;
}
export { V3 };
