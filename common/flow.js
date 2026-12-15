// Flow renderer: particle streams along 3D splines through the real parts, colour-coded by energy type,
// conversion nodes with in/out counters, and loss branches as heat puffs. Pure function of t.
import { THREE } from './materials.js';
import { FLOW_TYPES, C, bayer } from './palette.js';
import { rect } from './hud.js';
import { drawText, textWidth } from './font.js';
import { popScale, clamp, SAFE } from './core.js';

const v = new THREE.Vector3();
function worldPts(mech, F) {
  if (F.points) return F.points(mech).map(p => (p.isVector3 ? p.clone() : new THREE.Vector3(...p)));
  return F.anchors.map(n => { mech.anchors[n].getWorldPosition(v); return v.clone(); });
}
function hash(i) { let x = Math.imul(i ^ 0x9e3779b9, 0x85ebca6b); x ^= x >>> 13; x = Math.imul(x, 0xc2b2ae35); x ^= x >>> 16; return (x >>> 0) / 4294967296; }

export function drawFlows(ctx, t, T, mech) {
  const pt = T.procTime(t);
  for (const F of T.FLOWS) {
    if (t < F.t0 || t >= F.t1) continue;
    const fade = clamp((t - F.t0) / 0.4, 0, 1) * clamp((F.t1 - t) / 0.3, 0, 1);
    const pts = worldPts(mech, F);
    if (pts.length < 2) continue;
    const curve = new THREE.CatmullRomCurve3(pts, !!F.loop), len = curve.getLength();
    const col = FLOW_TYPES[F.type].c;
    // density proportional to the real rate (relative to the episode's reference rate)
    const N = Math.max(3, Math.round(F.density ?? (T.FLOW_DENSITY * F.rate / T.FLOW_REF)));
    const vis = Math.round(N * fade);
    const sp = (F.speed ?? 0.6) / len;                     // path fraction per second of process time
    for (let i = 0; i < vis; i++) {
      const u = ((i / N + pt * sp + hash(i + F.id.length * 97) * 0.02) % 1 + 1) % 1;
      const p = mech.projectV(curve.getPointAt(u)), q = mech.projectV(curve.getPointAt(Math.max(0, u - 0.025)));
      if (p.z > 1) continue;
      if (q.x !== p.x || q.y !== p.y) rect(ctx, q.x, q.y, 1, 1, col[0]);
      rect(ctx, p.x - 1, p.y - 1, 3, 3, col[0]);
      rect(ctx, p.x - 1, p.y - 1, 2, 2, col[1]);
      rect(ctx, p.x - 1, p.y - 1, 1, 1, col[2]);
    }
  }
}

// heat puffs leaving a node: emission count proportional to the lost rate
export function drawPuffs(ctx, t, T, mech, Nd) {
  if (!Nd.loss) return;
  const age0 = t - Nd.t0; if (age0 < 0 || t >= Nd.t1) return;
  const p0 = mech.project(Nd.anchor); if (p0.z > 1) return;
  const pt = T.procTime(t), rate = Nd.loss.puffs;              // puffs per second of process time
  const life = 1.4, kNow = Math.floor(pt * rate);
  const col = FLOW_TYPES[Nd.loss.type || 'heat'].c;
  for (let k = kNow; k > kNow - rate * life * 3 && k >= 0; k--) {
    const birth = k / rate; const age = (pt - birth) * (Nd.loss.slowInvariant ? 1 : 1);
    const ageV = age * T.slowAt(t) ** 0;                        // puffs drift in process time
    if (ageV > life || ageV < 0) continue;
    const h1 = hash(k * 13 + 1), h2 = hash(k * 7 + 3);
    const dx = (h1 - 0.5) * 22 * ageV + (Nd.loss.dir?.[0] || 0) * 30 * ageV, dy = -(18 + h2 * 16) * ageV + (Nd.loss.dir?.[1] || 0) * 30 * ageV;
    const x = Math.round(p0.x + dx), y = Math.round(p0.y + dy), r = Math.round(1 + ageV * 3);
    for (let yy = -r; yy <= r; yy++) for (let xx = -r; xx <= r; xx++) {
      if (xx * xx + yy * yy > r * r) continue;
      const fade = 1 - ageV / life;
      if (bayer(x + xx, y + yy) < fade * 0.85) rect(ctx, x + xx, y + yy, 1, 1, xx * xx + yy * yy < r * r * 0.3 ? col[2] : col[1]);
    }
  }
}
// node: pulsing marker + counter box (placed by the layout solver)
export function drawNode(ctx, t, T, mech, Nd, L) {
  if (Nd.noBox) return;
  const s = popScale(t, Nd.t0, Nd.t1); if (!s) return;
  const p = mech.project(Nd.anchor); if (p.z > 1) return;
  const pulse = (Math.floor(t * 8) % 2);
  rect(ctx, p.x - 3 - pulse, p.y - 3 - pulse, 7 + pulse * 2, 7 + pulse * 2, C.ink);
  rect(ctx, p.x - 2, p.y - 2, 5, 5, FLOW_TYPES[Nd.outType].c[2]);
  const rows = Nd.rows;                                     // [[text, type], ...]
  const w = Math.max(...rows.map(r => textWidth(r[0], 1))) + 16, h = rows.length * 10 + 6;
  const cands = []; for (const d of [18, 34, 52, 74]) cands.push(...(Nd.prefer === 'side' ? [[p.x + d + 20, p.y - h / 2], [p.x - w - d - 20, p.y - h / 2]] : [[p.x - w / 2, p.y - h - d], [p.x - w / 2, p.y + d], [p.x + d, p.y - h / 2], [p.x - w - d, p.y - h / 2]]));
  for (let k = 0; k < 16; k++) for (const sg of [1, -1]) cands.push([6, p.y - h / 2 + sg * k * 14], [SAFE.x1 - w - 2, p.y - h / 2 + sg * k * 14]);
  const b = L.place(w, h, cands, [{ x: p.x - 8, y: p.y - 8, w: 16, h: 16 }]); if (!b) return;
  if (s < 0.95) return;
  rect(ctx, b.x, b.y, w, h, C.ink); rect(ctx, b.x, b.y, w, 1, C.metal);
  rows.forEach(([tx, ty], i) => {
    rect(ctx, b.x + 3, b.y + 4 + i * 10, 6, 6, FLOW_TYPES[ty].c[1]);
    drawText(ctx, tx, b.x + 12, b.y + 3 + i * 10, FLOW_TYPES[ty].c[2], 1);
  });
}
