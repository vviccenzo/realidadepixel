// Episode "feixe": original hero (detailed), granite boulder, rubble, quarry set. No copyrighted design.
import { THREE, ramp } from '../../common/materials.js';
import { mesh, lathe, taperTube, extrude, roundRect } from '../../common/geom.js';
import { protagonist } from '../../common/protagonist.js';

const M = {};
const m = (k, o) => (M[k + JSON.stringify(o || {})] ||= ramp(k, o));
const sin = Math.sin, cos = Math.cos;
function rnd(seed) { let s = seed >>> 0; return () => { s = (s + 0x6D2B79F5) >>> 0; let t = s; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }

// Hero: athletic, teal tank top, navy joggers with a bone side stripe, red sneakers, taped hands, undercut, short beard.
export const HERO2 = protagonist({ legScale: 0.86, armScale: 0.9, wraps: 'bone' });
export const HERO = {
  skin: 'skin', top: 'teal', bottom: 'blue',  belt: 'ink', buckle: 'metal', collar: 'teal', shoe: 'red', sole: 'bone', lace: 'bone', sock: 'bone',
  eyeW: 'bone', iris: 'hair', mouth: 'red', nail: 'skin', hair: 'hair', longSleeve: false,
  tank: true, muscle: 0.22, wraps: 'bone', stripe: 'bone', stubble: 'hair',
  hairFn(head, mat) {
    // short faded sides and back
    head.add(mesh(lathe([[0.096, 0.095], [0.1, 0.13], [0.098, 0.17], [0.09, 0.2]], 18, 1.1, 0.95, Math.PI * 0.85, Math.PI * 1.3), mat('hair', { bias: -0.12 })));
    // volume on top, swept back in thick locks
    head.add(mesh(lathe([[0.0, 0.262], [0.05, 0.255], [0.085, 0.232], [0.1, 0.2]], 18, 1.12, 0.92), mat('hair')));
    for (let i = 0; i < 7; i++) {
      const z = -0.06 + i * 0.02, lift = 0.012 * sin(i * 1.7);
      head.add(mesh(taperTube([[0.1, 0.235 + lift, z], [0.06, 0.275 + lift, z * 1.05], [-0.01, 0.272, z * 1.1], [-0.07, 0.245, z * 1.15]], u => 0.02 * (1 - u * 0.65), 12, 5), mat('hair', { bias: 0.08 * (i % 2) })));
    }
    head.add(mesh(taperTube([[0.105, 0.232, 0.03], [0.112, 0.245, 0.0], [0.1, 0.25, -0.04]], u => 0.014 * (1 - u * 0.5), 8, 4), mat('hair', { bias: 0.12 })));  // front quiff
  },
};

// granite boulder (~1 m³): noisy icosahedron, speckled
export function buildBoulder() {
  const g = new THREE.IcosahedronGeometry(0.62, 2), p = g.attributes.position, r = rnd(4);
  for (let i = 0; i < p.count; i++) {
    const x = p.getX(i), y = p.getY(i), z = p.getZ(i), n = 1 + 0.12 * sin(x * 7 + z * 3) + 0.08 * cos(y * 9 - x * 4) + 0.06 * sin(z * 11);
    p.setXYZ(i, x * n * 1.1, y * n * 0.86, z * n);
  }
  g.computeVertexNormals();
  const grp = new THREE.Group();
  const b = mesh(g, m('metal', { bias: 0.15, stripe: 0 })); b.position.y = 0.5; grp.add(b);
  for (let i = 0; i < 26; i++) {      // feldspar / mica specks
    const a = r() * Math.PI * 2, e = (r() - 0.3) * 1.2, rr = 0.66;
    grp.add(mesh(new THREE.IcosahedronGeometry(0.03 + r() * 0.03, 0), m(i % 3 ? 'bone' : 'red', { bias: -0.2 }), cos(a) * cos(e) * rr * 1.05, 0.5 + sin(e) * rr * 0.82, sin(a) * cos(e) * rr * 0.95));
  }
  return grp;
}
// rubble left after the blast
export function buildRubble() {
  const g = new THREE.Group(), r = rnd(11);
  for (let i = 0; i < 16; i++) {
    const s = 0.08 + r() * 0.18, a = r() * Math.PI * 2, d = 0.3 + r() * 1.1;
    const c = mesh(new THREE.DodecahedronGeometry(s, 0), m('metal', { bias: 0.1 * (i % 3) }), cos(a) * d, s * 0.6, sin(a) * d);
    c.rotation.set(r() * 3, r() * 3, r() * 3); g.add(c);
  }
  return g;
}
// quarry: dusty ground, scattered stones, a stepped rock wall far behind
export function buildQuarry() {
  const g = new THREE.Group(), r = rnd(21);
  g.add(mesh(extrude(roundRect(30, 30, 0.5), 0.05, 0.01).rotateX(Math.PI / 2), m('hair', { bias: 0.15, noOutline: true }), 0, -0.05, 0));
  for (let i = 0; i < 40; i++) {
    const s = 0.05 + r() * 0.22, x = -4 + r() * 12, z = -6 + r() * 9; if (Math.abs(z) < 2.2 && x > -3.5 && x < 5) continue;
    const st = mesh(new THREE.DodecahedronGeometry(s, 0), m(i % 4 ? 'metal' : 'hair', { bias: -0.1 * (i % 3) }), x, s * 0.5, z); st.rotation.set(r() * 3, r() * 3, r() * 3); g.add(st);
  }
  for (let k = 0; k < 4; k++) {   // terraced wall
    const h = 1.2 + k * 1.1, wall = mesh(extrude([[-14, 0], [14, 0], [14, h], [-14, h]], 1.2, 0.1), m('skin', { bias: -0.35 - k * 0.08 }), 0, 0, -11 - k * 1.6);
    g.add(wall);
  }
  return g;
}
