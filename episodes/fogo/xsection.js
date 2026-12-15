// 2D cross-section of the upper arm, drawn straight into pixels (palette colours only).
// World = 360x640 units; a 2D camera (cx, cy, zoom) samples it with nearest neighbour, so zooming makes pixels chunkier.
import { RAMPS, bayer } from '../../common/palette.js';
import { B } from './timeline.js';

const W = 360, H = 640, TAU = Math.PI * 2;
const U = h => ((0xff << 24) | (parseInt(h.slice(5, 7), 16) << 16) | (parseInt(h.slice(3, 5), 16) << 8) | parseInt(h.slice(1, 3), 16)) >>> 0;
const P = Object.fromEntries(Object.entries(RAMPS).map(([k, v]) => [k, v.map(U)]));
const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const sm = u => { u = cl(u); return u * u * (3 - 2 * u); };
const lerp = (a, b, u) => a + (b - a) * u;
function rng(seed) { let s = seed >>> 0; return () => { s = (s + 0x6D2B79F5) >>> 0; let t = s; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }

// ---------- raster ----------
class Ras {
  constructor() { this.b = new Uint32Array(W * H); }
  px(x, y, c) { x = Math.round(x); y = Math.round(y); if (x >= 0 && x < W && y >= 0 && y < H) this.b[y * W + x] = c; }
  get(x, y) { x = Math.round(x); y = Math.round(y); return x >= 0 && x < W && y >= 0 && y < H ? this.b[y * W + x] : 0; }
  rect(x, y, w, h, c) { for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) this.px(x + i, y + j, c); }
  disc(cx, cy, r, c, dith = 1) { const R = Math.ceil(r); for (let y = -R; y <= R; y++) for (let x = -R; x <= R; x++) if (x * x + y * y <= r * r && (dith >= 1 || bayer(cx + x, cy + y) < dith)) this.px(cx + x, cy + y, c); }
  ring(cx, cy, r, c, th = 1) { const R = Math.ceil(r + th); for (let y = -R; y <= R; y++) for (let x = -R; x <= R; x++) { const d = Math.sqrt(x * x + y * y); if (d <= r + th / 2 && d > r - th / 2) this.px(cx + x, cy + y, c); } }
  ellipse(cx, cy, rx, ry, rot, fill, edge) {
    const R = Math.ceil(Math.max(rx, ry)) + 1, ca = Math.cos(rot), sa = Math.sin(rot);
    for (let y = -R; y <= R; y++) for (let x = -R; x <= R; x++) {
      const u = (x * ca + y * sa) / rx, v = (-x * sa + y * ca) / ry, d = u * u + v * v;
      if (d <= 1) this.px(cx + x, cy + y, edge && d > 0.62 ? edge : fill);
    }
  }
  // star-shaped blob: r(a) from fn, filled, with a 2 px edge
  blob(cx, cy, rf, fill, edge, inner) {
    const R = 60;
    for (let y = -R; y <= R; y++) for (let x = -R; x <= R; x++) {
      const d = Math.hypot(x, y); if (d > R) continue;
      const r = rf(Math.atan2(y, x));
      if (d <= r) this.px(cx + x, cy + y, d > r - 2 ? edge : (inner && d > r - 5 && bayer(cx + x, cy + y) < 0.5 ? inner : fill));
    }
  }
  line(x0, y0, x1, y1, c, th = 1) {
    const n = Math.ceil(Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0))) + 1;
    for (let i = 0; i <= n; i++) { const x = lerp(x0, x1, i / n), y = lerp(y0, y1, i / n); if (th > 1) this.rect(Math.round(x - th / 2), Math.round(y - th / 2), th, th, c); else this.px(x, y, c); }
  }
}

function remap(R, map, amt, fromY = 0, spread = 0) {
  if (amt <= 0) return;
  const b = R.b;
  for (let y = 0; y < H; y++) { const a = spread ? cl(amt * 1.7 - (y - fromY) / spread) : amt; if (a <= 0) continue; for (let x = 0; x < W; x++) { const i = y * W + x, m = map.get(b[i]); if (m !== undefined && bayer(x, y) < a) b[i] = m; } }
}
// ---------- layout (world units = px at zoom 1) ----------
const SK0 = 112, FAT0 = 180, FAT1 = 268, VES = 300, MUS0 = 326, MUS1 = 560;
const fatTop = x => FAT0 + 4 * Math.sin(x / 31);
const vesY = x => VES + 4 * Math.sin(x / 47 + 0.6);
export const FIBRES = Array.from({ length: 6 }, (_, i) => ({ y0: MUS0 + 4 + i * 39, h: 35 }));
export const MITO = [[200, 402], [214, 410], [188, 412], [92, 476], [284, 362], [150, 520], [250, 446]];

let STATIC = null;
function buildStatic() {
  const R = new Ras(), r = rng(3);
  R.b.fill(P.ink[0]);
  // skin: epidermis rows + dermis
  for (let row = 0; row < 4; row++) for (let x0 = -6 + (row % 2) * 6; x0 < W; x0 += 12) R.ellipse(x0 + 6, SK0 + 6 + row * 8, 6, 4, 0, row ? P.skin[4] : P.bone[2], row ? P.skin[2] : P.bone[1]);
  for (let y = SK0 + 36; y < FAT0 + 6; y++) for (let x = 0; x < W; x++) if (y < fatTop(x)) R.b[y * W + x] = bayer(x, y) < 0.25 ? P.red[3] : P.skin[3];
  for (let x = 40; x < W; x += 110) for (let i = 0; i < 52; i++) R.px(x + Math.sin(i / 9) * 2, SK0 - 8 + i, i < 14 ? P.hair[1] : P.hair[2]);   // hair follicles
  // fat lobules
  const pts = []; for (let y = FAT0 - 10; y < FAT1 + 20; y += 26) for (let x = -20; x < W + 30; x += 30) pts.push([x + (r() - 0.5) * 14 + ((y / 26) % 2) * 15, y + (r() - 0.5) * 10]);
  for (let y = FAT0 - 6; y < FAT1; y++) for (let x = 0; x < W; x++) {
    if (y < fatTop(x)) continue;
    let d1 = 1e9, d2 = 1e9; for (const p of pts) { const d = (p[0] - x) ** 2 + (p[1] - y) ** 2; if (d < d1) { d2 = d1; d1 = d; } else if (d < d2) d2 = d; }
    const e = Math.sqrt(d2) - Math.sqrt(d1);
    R.b[y * W + x] = e < 2 ? P.gold[1] : e < 3.5 ? P.gold[2] : Math.sqrt(d1) < 4 ? P.gold[4] : P.gold[3];
  }
  // fascia + vessel band background
  for (let y = FAT1; y < MUS0; y++) for (let x = 0; x < W; x++) R.b[y * W + x] = y < FAT1 + 3 ? P.bone[1] : (bayer(x, y) < 0.3 ? P.red[3] : P.skin[3]);
  for (let x = 0; x < W; x++) { const c = vesY(x); for (let y = Math.round(c - 13); y <= c + 13; y++) { const d = Math.abs(y - c); R.px(x, y, d > 10 ? P.red[1] : d > 9 ? P.red[3] : P.red[0]); } }
  // capillaries into the muscle
  for (let x = 60; x < W; x += 75) for (let i = 0; i < MUS1 - VES; i++) { const yy = VES + 12 + i, xx = x + 8 * Math.sin(i / 23 + x); R.px(xx, yy, P.red[2]); }
  // bone
  for (let y = MUS1; y < H; y++) for (let x = 0; x < W; x++) { const e = y - MUS1 - 4 * Math.sin(x / 50); R.b[y * W + x] = e < 0 ? P.skin[2] : e < 3 ? P.bone[1] : e < 40 ? (bayer(x, y) < 0.12 ? P.bone[1] : P.bone[2]) : (bayer(x, y) < 0.4 ? P.red[2] : P.red[3]); }
  for (let k = 0; k < 18; k++) { const x = r() * W, y = MUS1 + 10 + r() * 24; R.ring(x, y, 4, P.bone[1], 1); R.disc(x, y, 1.2, P.bone[0]); }
  return R.b;
}

// ---------- story curves ----------
const whatAmt = st => st < B.what[0] ? 0 : sm((st - B.what[0]) / 0.6);
const heatAmt = st => st < B.what[0] ? 0 : sm((st - B.what[0] - 0.6) / 2.6);
const charAmt = st => st < 21.0 ? 0 : sm((st - 21.0) / 2.6);
export const tempAt = t => { const h = heatAmt(Math.min(t, B.freeze[0] - 0.01)); return Math.round(37 + 963 * h * h); };
const GL = { x: 180, y: 206, rx: 30, ry: 20 };
const PANEL = { x: 18, y: 462, w: 324, h: 150 };

function drawFibresStatic(R, k0) {
  FIBRES.forEach((f, k) => {
    for (let y = f.y0; y < f.y0 + f.h; y++) { const edge = y === f.y0 || y === f.y0 + f.h - 1, rim = y < f.y0 + 3 || y > f.y0 + f.h - 4;
      for (let x = 0; x < W; x++) { if (edge) { R.b[y * W + x] = P.skin[2]; continue; } const u = (((x + k * 13) / 7) % 1 + 1) % 1; R.b[y * W + x] = u < 0.08 ? P.red[0] : u < 0.5 ? (rim ? P.red[1] : P.red[2]) : (rim ? P.red[2] : P.red[3]); } }
  });
}
function gland(R, t, fill, pop) {
  if (pop <= 0) return;
  const rx = GL.rx * pop, ry = GL.ry * pop;
  for (let y = -ry; y <= ry; y++) for (let x = -rx; x <= rx; x++) { const d = (x * x) / (rx * rx) + (y * y) / (ry * ry); if (d > 1) continue;
    const lvl = GL.y + ry - 2 * ry * fill; R.px(GL.x + x, GL.y + y, d > 0.8 ? P.lav[0] : GL.y + y > lvl ? (bayer(GL.x + x, GL.y + y) < 0.3 ? P.gold[4] : P.gold[3]) : P.lav[1]); }
  for (let y = SK0; y < GL.y - ry; y++) { R.px(GL.x - 2, y, P.lav[0]); R.px(GL.x - 1, y, P.lav[1]); R.px(GL.x, y, P.lav[1]); R.px(GL.x + 1, y, P.lav[0]); }   // duct to the palm surface
}
// original pixel bombardier-like beetle (generic insect): orange head and legs, dark elytra; spray puffs in pulses
function beetle(R, t, x, y, spraying) {
  const k = 2;
  for (let i = 0; i < 3; i++) { const lx = x - 14 * k + i * 12 * k, w = Math.sin(t * 14 + i) * 2 * k; R.line(lx, y + 6 * k, lx - 4 * k + w, y + 16 * k, P.gold[1], 3); R.line(lx, y - 6 * k, lx - 4 * k - w, y - 16 * k, P.gold[1], 3); }
  R.ellipse(x, y, 22 * k, 11 * k, 0, P.blue[0], P.ink[0]); R.ellipse(x - 4 * k, y - 4 * k, 14 * k, 3.5 * k, 0, P.blue[1]); R.line(x - 20 * k, y, x + 14 * k, y, P.ink[0], 2);
  R.ellipse(x + 24 * k, y, 8 * k, 7 * k, 0, P.gold[2], P.gold[1]); R.disc(x + 28 * k, y - 3 * k, 2.5, P.ink[0]); R.line(x + 30 * k, y - 4 * k, x + 42 * k, y - 14 * k, P.gold[1], 2); R.line(x + 30 * k, y + 3 * k, x + 42 * k, y + 12 * k, P.gold[1], 2);
  if (spraying) for (let j = 0; j < 14; j++) { const ph = ((t * 6 + j / 14) % 1), px = x - 24 * k - ph * 80, py = y + Math.sin(j * 2.3) * ph * 18; if (Math.floor(t * 30 + j) % 2) R.disc(px, py, 2 + ph * 6, ph < 0.35 ? P.bone[3] : P.bone[2], 0.8 * (1 - ph)); }
}
function panel(R, k) { for (let y = PANEL.y; y < PANEL.y + PANEL.h; y++) for (let x = PANEL.x; x < PANEL.x + PANEL.w; x++) { const e = x < PANEL.x + 2 || x >= PANEL.x + PANEL.w - 2 || y < PANEL.y + 2 || y >= PANEL.y + PANEL.h - 2; if (e) R.b[y * W + x] = P.gold[2]; else if (bayer(x, y) < k) R.b[y * W + x] = P.ink[1]; } }
function bottle(R, x, y, fill) { for (let yy = 0; yy < 60; yy++) for (let xx = 0; xx < 30; xx++) { const neck = yy < 12 && (xx < 9 || xx > 20); if (neck) continue; const edge = xx === 0 || xx === 29 || yy === 59 || (yy < 12 && (xx === 9 || xx === 20)); R.px(x + xx, y + yy, edge ? P.metal[3] : 59 - yy < fill * 47 ? (yy % 4 ? P.gold[3] : P.gold[4]) : P.ink[2]); } R.rect(x + 9, y - 4, 12, 4, P.red[2]); }
function clock(R, x, y, t, spin) { R.disc(x, y, 26, P.bone[2]); R.ring(x, y, 26, P.metal[1], 2); for (let i = 0; i < 12; i++) { const a = i / 12 * TAU; R.px(x + Math.cos(a) * 21, y + Math.sin(a) * 21, P.ink[0]); } const a1 = t * spin, a2 = t * spin / 12; R.line(x, y, x + Math.cos(a1) * 19, y + Math.sin(a1) * 19, P.ink[0], 2); R.line(x, y, x + Math.cos(a2) * 12, y + Math.sin(a2) * 12, P.red[2], 2); }

export function drawWorld(t, out) {
  if (!STATIC) STATIC = buildStatic();
  const R = new Ras(); R.b.set(STATIC);
  let st = t, rev = 0;
  if (t >= B.freeze[0] && t < B.freeze[1]) st = B.freeze[0] - 0.01;
  if (t >= B.back[0] && t < B.back[1]) { rev = (t - B.back[0]) / (B.back[1] - B.back[0]); st = lerp(B.freeze[0] - 0.01, B.what[0], rev); }
  const hyp = st >= B.what[0] && st < B.freeze[0] && t < B.back[1];
  const h = hyp ? heatAmt(st) : 0, ch = hyp ? charAmt(st) : 0, w = hyp ? whatAmt(st) : 0;
  const tags = {};
  drawFibresStatic(R);
  MITO.forEach(([x, y]) => { R.ellipse(x, y, 7, 3.6, 0.15, P.gold[2], P.gold[1]); });
  // blood + fat beads heading to the gland while it makes fuel
  for (let i = 0; i < 20; i++) { const x = ((i * 41 + st * 52) % (W + 20)) - 10, y = vesY(x) + Math.sin(i * 2.3) * 5; R.ellipse(x, y, 4, 2.4, 0.2 * Math.sin(i), P.red[2], P.red[1]); }
  const making = st >= B.fuel[0] && st < B.rate[1];
  if (making) for (let i = 0; i < 24; i++) {
    const ph = ((st * 0.4 + i / 24) % 1), x0 = 30 + (i * 53) % 300; let x, y;
    if (ph < 0.35) { x = x0; y = lerp(FAT1 - 20, vesY(x0), ph / 0.35); } else if (ph < 0.7) { x = x0 + (ph - 0.35) / 0.35 * 60; y = vesY(x) + Math.sin(i) * 4; } else { const u = (ph - 0.7) / 0.3; x = lerp(x0 + 60, GL.x, u); y = lerp(vesY(x0 + 60), GL.y + 12, u); }
    R.disc(x, y, 1.6, P.gold[4]);
  }
  // the gland: appears, then fills with fuel
  const pop = st < B.gland[0] ? 0 : Math.min(1, (st - B.gland[0]) / 0.35) * (1 + 0.15 * Math.max(0, 1 - (st - B.gland[0] - 0.35) / 0.3));
  const fill = st < B.fuel[0] ? 0.08 : hyp ? Math.max(0.1, 1 - (st - B.what[0]) / 5.4) : Math.min(0.9, 0.08 + (st - B.fuel[0]) * 0.012);
  gland(R, st, fill, pop); tags.gland = [GL.x + 20, GL.y - 10];
  // hypothetical: fuel jets up the duct and ignites above the palm; heat and charring spread down from the surface
  if (hyp) {
    const rf = rng(17);
    for (let i = 0; i < 30; i++) { const u = ((st * 3 + i / 30) % 1); R.disc(GL.x + Math.sin(i * 3) * 0.6, lerp(GL.y - 18, SK0, u), 1.3, P.gold[4]); }
    remap(R, HOT, h * 0.7);
    if (ch > 0) for (let y = 0; y < H; y++) { const a = cl(ch * 1.6 - (y - SK0) / 120); if (a <= 0) continue; for (let x = 0; x < W; x++) { const i = y * W + x, m = CHAR.get(R.b[i]); if (m !== undefined && bayer(x, y) < a) R.b[i] = m; } }
    // flame: a roaring tongue above the palm
    for (let i = 0; i < 420 * w; i++) { const ph = rf(), life = ((st * (1.4 + rf()) + ph) % 1), x = GL.x + (rf() - 0.5) * (10 + life * 120) + Math.sin(st * 9 + i) * 5 * life, y = SK0 - 4 - life * 150; const c = life < 0.15 ? P.bone[3] : life < 0.4 ? P.gold[4] : life < 0.7 ? P.gold[3] : life < 0.9 ? P.red[3] : P.red[2]; R.disc(x, y, 1 + (1 - life) * 3, c, life > 0.85 ? 0.5 : 1); }
    tags.flame = [GL.x + 16, SK0 - 60];
  }
  tags.skin = [GL.x + 36, SK0 + 14]; tags.flame = tags.flame || [GL.x, SK0 - 40];
  // the inset panel: beetle, then the bottle and the clock
  const inBeetle = (st >= B.beetle[0] && st < B.fuel[0]) || (st >= B.real[0] && !hyp), inRate = st >= B.rate[0] && st < B.what[0];
  if (inBeetle || inRate) {
    panel(R, 0.92);
    if (inBeetle) { beetle(R, st, 214, PANEL.y + 78, true); tags.beetle = [236, PANEL.y + 58]; tags.spray = [120, PANEL.y + 74]; }
    if (inRate) { const k = cl((st - B.rate[0]) / 1.2); bottle(R, 84, PANEL.y + 46, k); clock(R, 236, PANEL.y + 78, st, 18); tags.bottle = [100, PANEL.y + 56]; tags.clock = [266, PANEL.y + 62]; }
  }
  tags.beetle = tags.beetle || [222, PANEL.y + 66]; tags.spray = tags.spray || [130, PANEL.y + 72]; tags.bottle = tags.bottle || [100, PANEL.y + 56]; tags.clock = tags.clock || [266, PANEL.y + 62];
  if (t >= B.freeze[0] && t < B.freeze[1]) { const k = Math.min(1, (t - B.freeze[0]) / 0.2); remap(R, DIM, k); remap(R, DIM, k); remap(R, DIM, k * 0.9); }
  out.world = R.b; out.tags = tags; out.heat = hyp ? Math.max(h, w * 0.3) : 0; out.rev = rev;
  return out;
}
const HOT = new Map([[P.red[2], P.red[3]], [P.red[3], P.red[4]], [P.skin[3], P.red[3]], [P.skin[4], P.red[4]], [P.gold[3], P.gold[4]], [P.bone[2], P.bone[3]]]);
const CHAR = new Map([[P.skin[4], P.hair[1]], [P.skin[3], P.hair[0]], [P.skin[2], P.ink[0]], [P.bone[2], P.hair[2]], [P.bone[1], P.hair[1]], [P.red[3], P.hair[1]], [P.red[4], P.hair[2]], [P.red[2], P.hair[0]], [P.gold[3], P.hair[2]], [P.gold[4], P.hair[3]], [P.hair[2], P.hair[0]]]);
const DIM = new Map(Object.values(P).flatMap(r => r.map((c, i) => [c, r[Math.max(0, i - 1)]])));

// ---------- 2D camera ----------
const CAM = [
  [6.8, 180, 250, 1.9], [8.0, 180, 240, 1.3], [9.6, 180, 240, 1.3], [10.2, 170, 540, 1.5], [12.4, 170, 540, 1.5], [13.0, 180, 300, 1.0],
  [15.4, 180, 300, 1.0], [16.0, 165, 540, 1.5], [18.6, 165, 540, 1.5], [19.2, 180, 200, 1.1], [24.0, 180, 210, 1.15], [27.0, 180, 210, 1.15],
  [28.0, 170, 540, 1.5], [29.0, 170, 540, 1.5], [29.4, 180, 300, 1.6], [30.0, 180, 112, 3.2],
];
export function cam2D(t) {
  let i = 0; while (i < CAM.length - 2 && CAM[i + 1][0] <= t) i++;
  const [t0, x0, y0, z0] = CAM[i], [t1, x1, y1, z1] = CAM[i + 1], u = sm((t - t0) / (t1 - t0));
  return { cx: lerp(x0, x1, u), cy: lerp(y0, y1, u), z: Math.exp(lerp(Math.log(z0), Math.log(z1), u)) };
}
export const toScreen = (c, x, y) => [Math.round((x - c.cx) * c.z + 180), Math.round((y - c.cy) * c.z + 320)];

export function render2D(ctx, t) {
  const o = drawWorld(t, {}), c = cam2D(t), img = ctx.createImageData(W, H), d = new Uint32Array(img.data.buffer), bg = P.ink[0];
  const shake = o.heat > 0.6 ? (o.heat - 0.6) * 4 : 0;
  for (let y = 0; y < H; y++) {
    const wob = o.heat * 1.6 * Math.sin(y * 0.11 + t * 18) + (o.rev ? (Math.sin(y * 0.7 + t * 90) > 0.93 ? 8 : 0) : 0) + shake * Math.sin(t * 47);
    const wy = Math.floor((y - 320) / c.z + c.cy);
    for (let x = 0; x < W; x++) {
      const wx = Math.floor((x + wob - 180) / c.z + c.cx);
      d[y * W + x] = wx >= 0 && wx < W && wy >= 0 && wy < H ? o.world[wy * W + wx] : bg;
    }
  }
  ctx.putImageData(img, 0, 0);
  const tags = {}; for (const k in o.tags) tags[k] = toScreen(c, ...o.tags[k]);
  return { tags, cam: c };
}
