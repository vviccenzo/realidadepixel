// 2D cross-section of the wrist under the watch, drawn straight into pixels (palette colours only).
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

// ---------- layout ----------
export const TOP = 150;                       // top of the skin (bottom of the watch)
const epiBot = x => 232 + 8 * Math.sin(x / 23 + 1) + 3 * Math.sin(x / 9);
const vesY = x => 488 + 3 * Math.sin(x / 41);
export const CELLS = [
  { id: 'A', x: 92, y: 340, r: 24, ph: 0.3 },
  { id: 'B', x: 196, y: 302, r: 30, ph: 1.7 },
  { id: 'C', x: 286, y: 372, r: 23, ph: 2.9 },
];
export const BATT = { x: 180, y: 124 };

// ---------- static layer (built once) ----------
let STATIC = null;
function buildStatic() {
  const R = new Ras(), r = rng(7);
  R.b.fill(P.ink[0]);
  // fat: voronoi lobules
  const pts = []; for (let y = 490; y < H + 40; y += 30) for (let x = -20; x < W + 40; x += 34) pts.push([x + (r() - 0.5) * 18 + ((y / 30) % 2) * 17, y + (r() - 0.5) * 14]);
  for (let y = 470; y < H; y++) for (let x = 0; x < W; x++) {
    if (y < vesY(x) + 12) continue;
    let d1 = 1e9, d2 = 1e9; for (const p of pts) { const d = (p[0] - x) ** 2 + (p[1] - y) ** 2; if (d < d1) { d2 = d1; d1 = d; } else if (d < d2) d2 = d; }
    const e = Math.sqrt(d2) - Math.sqrt(d1);
    R.b[y * W + x] = e < 2.2 ? P.gold[1] : e < 4 ? (bayer(x, y) < 0.5 ? P.gold[2] : P.gold[3]) : Math.sqrt(d1) < 5 ? P.gold[4] : P.gold[3];
  }
  // dermis: warm matrix, mottled, with collagen fibres
  for (let y = TOP; y < H; y++) for (let x = 0; x < W; x++) {
    if (y < epiBot(x) || y >= vesY(x) - 12) continue;
    const n = Math.sin(x * 0.07 + Math.sin(y * 0.05) * 2) + Math.sin(y * 0.09 - x * 0.03);
    R.b[y * W + x] = n > 1.1 && bayer(x, y) < 0.5 ? P.red[3] : n < -1.2 && bayer(x, y) < 0.4 ? P.skin[2] : P.skin[3];
  }
  for (let k = 0; k < 26; k++) {             // collagen: long wavy fibres
    let x = r() * W, y = 250 + r() * 210; const a = (r() - 0.5) * 0.8, len = 60 + r() * 120, c = r() < 0.6 ? P.red[4] : P.skin[2];
    for (let i = 0; i < len; i++) { const xx = x + Math.cos(a) * i, yy = y + Math.sin(a) * i + 3 * Math.sin(i / 7 + k); if (yy > epiBot(xx) + 3 && yy < vesY(xx) - 14) R.px(xx, yy, c); }
  }
  for (let k = 0; k < 16; k++) {             // fibroblasts
    const x = 10 + r() * 340, y = 260 + r() * 190; if (CELLS.some(c => Math.hypot(c.x - x, c.y - y) < c.r + 14)) continue;
    const a = (r() - 0.5) * 0.9; R.ellipse(x, y, 9, 3.5, a, P.skin[4], P.skin[1]); R.disc(x, y, 1.6, P.skin[1]);
  }
  // epidermis: rows of keratinocytes, basal row darker
  for (let row = 0; row < 9; row++) {
    const y0 = 164 + row * 9;
    for (let x0 = -6 + (row % 2) * 6; x0 < W; x0 += 12) {
      const cy = y0 + 4; if (cy > epiBot(x0 + 6) - 3) { if (cy < epiBot(x0 + 6) + 2) { R.ellipse(x0 + 6, epiBot(x0 + 6) - 4, 5, 5, 0, P.skin[3], P.skin[1]); R.disc(x0 + 6, epiBot(x0 + 6) - 4, 1.5, P.skin[1]); } continue; }
      const f = row < 2 ? P.bone[2] : P.skin[4];
      R.ellipse(x0 + 6, cy, 6, 4.3, 0, f, row < 2 ? P.bone[1] : P.skin[2]);
      if (row >= 2) R.disc(x0 + 6, cy, 1.4, P.skin[1]);
    }
  }
  for (let x = 0; x < W; x++) { const e = Math.round(epiBot(x)); R.px(x, e, P.skin[1]); R.px(x, e + 1, P.red[1]); }
  // stratum corneum: flat flakes
  for (let y = TOP; y < 164; y += 3) for (let x = 0; x < W; x++) if ((x + y * 7) % 37 > 3) R.px(x, y, (y / 3) % 2 ? P.bone[1] : P.bone[2]);
  // capillary loops into the papillae
  for (let x = 30; x < W; x += 72) { const yb = epiBot(x) + 4; for (let i = 0; i < 70; i++) { const yy = yb + i, s = Math.sin(i / 70 * Math.PI) * 6; R.px(x - s, yy, P.red[2]); R.px(x + s, yy, P.red[2]); } }
  // nerve
  for (let y = 236; y < 478; y++) for (let dx = -5; dx <= 5; dx++) { const x = 326 + dx + 2 * Math.sin(y / 30); R.px(x, y, Math.abs(dx) > 3 ? P.teal[1] : dx === -2 ? P.teal[3] : P.teal[2]); }
  // blood vessel walls + lumen
  for (let x = 0; x < W; x++) { const c = vesY(x); for (let y = Math.round(c - 12); y <= c + 12; y++) { const d = Math.abs(y - c); R.px(x, y, d > 9 ? P.red[1] : d > 8 ? P.red[3] : P.red[0]); } }
  // watch bottom (case back), cut open to show the battery
  for (let y = 92; y < TOP; y++) for (let x = 24; x < 336; x++) {
    const edge = y < 95 || x < 27 || x > 332;
    R.px(x, y, edge ? P.metal[1] : y < 100 ? P.metal[3] : y > TOP - 5 ? P.metal[1] : (bayer(x, y) < 0.2 ? P.metal[3] : P.metal[2]));
  }
  for (let x = 30; x < 336; x += 26) R.disc(x, 140, 1.6, P.metal[4]);
  R.rect(112, 102, 136, 40, P.ink[1]); R.rect(112, 102, 136, 1, P.metal[0]); R.rect(112, 141, 136, 1, P.metal[0]);
  R.rect(116, 104, 128, 3, P.green[1]);                                   // circuit board edge
  for (let x = 120; x < 240; x += 14) R.rect(x, 104, 6, 2, P.gold[2]);
  R.rect(132, 110, 96, 28, P.metal[3]); R.rect(134, 112, 92, 24, P.metal[2]); R.rect(132, 110, 96, 2, P.metal[4]);   // coin cell
  // strap pieces either side
  for (let x = 0; x < 24; x++) for (let y = 122; y < TOP; y++) R.px(x, y, (x % 6) ? P.hair[2] : P.hair[1]);
  for (let x = 336; x < W; x++) for (let y = 122; y < TOP; y++) R.px(x, y, (x % 6) ? P.hair[2] : P.hair[1]);
  return R.b;
}

// ---------- story curves ----------
export function signalRate(t) { return t >= B.signal[0] && t < B.stall[0] ? 9 : t >= B.stall[0] && t < B.battery[1] ? 1.2 : 0; }
export const batteryBars = t => t < B.stall[0] ? 4 : t < B.battery[1] ? Math.max(0, Math.ceil(4 * (1 - (t - B.stall[0]) / (B.battery[1] - 0.2 - B.stall[0])))) : 0;
const alienAmt = t => t < B.what[0] ? 0 : sm((t - B.what[0] - 0.8) / 2.6);
const heatAmt = t => t < B.what[0] ? 0 : sm((t - B.what[0] - 1.4) / 3.6);
const floodAmt = t => t < B.what[0] ? 0 : sm((t - B.what[0]) / 0.9);
export const tempAt = t => Math.round(37 + 63 * heatAmt(t));
const buildAmt = t => t < B.build[0] ? 0 : t < B.stall[0] ? 1 : t < B.stall[1] ? 1 - (t - B.stall[0]) / (B.stall[1] - B.stall[0]) : 0;

// spark paths: battery -> each cell nucleus
const sparkPath = (c, u) => { const x0 = BATT.x + (c.x - BATT.x) * 0.15, y0 = TOP - 4, mx = (x0 + c.x) / 2 + (c.id === 'B' ? 30 : -20), my = (y0 + c.y) / 2 - 10; const a = (1 - u) * (1 - u), b = 2 * u * (1 - u), d = u * u; return [a * x0 + b * mx + d * c.x, a * y0 + b * my + d * c.y]; };
export function sparkAnchor(t) { const c = CELLS[0], u = ((t * 1.1) % 1) * 0.8 + 0.1; return sparkPath(c, 0.45); }

// ---------- dynamic drawing ----------
function drawCell(R, c, t, s) {
  const wob = a => c.r * (1 + 0.05 * Math.sin(3 * a + t * 1.3 + c.ph) + 0.035 * Math.sin(5 * a - t * 0.9 + c.ph * 2));
  const al = s.alien;
  // crystal shards grow out of the membrane when the cell "changes"
  if (al > 0.05) for (let k = 0; k < 7; k++) {
    const a = k / 7 * TAU + c.ph, L = c.r * (0.25 + 0.55 * al) * (0.7 + 0.3 * Math.sin(k * 3.1)), r0 = wob(a) - 2;
    for (let i = 0; i < L; i++) { const w = (1 - i / L) * 3.5; for (let j = -w; j <= w; j++) { const x = c.x + Math.cos(a) * (r0 + i) - Math.sin(a) * j, y = c.y + Math.sin(a) * (r0 + i) + Math.cos(a) * j; R.px(x, y, j > w - 1.2 ? P.teal[1] : j < 0 ? P.teal[4] : P.teal[3]); } }
  }
  R.blob(c.x, c.y, wob, P.red[4], P.red[1], P.skin[4]);
  // mitochondria
  const mito = [[-0.55, 0.45, 0.4], [0.5, 0.5, -0.5], [0.15, -0.62, 0.2]].map(([dx, dy, a]) => [c.x + dx * c.r, c.y + dy * c.r, a]);
  for (const [x, y, a] of mito) { R.ellipse(x, y, c.r * 0.24, c.r * 0.12, a, P.gold[2], P.gold[1]); R.line(x - Math.cos(a) * c.r * 0.14, y - Math.sin(a) * c.r * 0.14, x + Math.cos(a) * c.r * 0.14, y + Math.sin(a) * c.r * 0.14, P.gold[3]); }
  // nucleus + DNA (strands separate while it is read)
  const nx = c.x - c.r * 0.08, ny = c.y - c.r * 0.06, nr = c.r * 0.42;
  R.disc(nx, ny, nr + 1, P.ink[0]); R.disc(nx, ny, nr, P.blue[1]); R.disc(nx - 1, ny - 1, nr * 0.75, P.blue[2], 0.5);
  if (s.glow > 0) R.ring(nx, ny, nr + 2 + Math.sin(t * 12) * 0.8, P.green[2], 1.5 * s.glow + 0.5);
  const open = s.unzip;
  for (let i = -nr * 0.8; i <= nr * 0.8; i += 0.5) {
    const ph = i / 3 + t * 4, y1 = ny + Math.sin(ph) * nr * 0.28 - open * nr * 0.25, y2 = ny - Math.sin(ph) * nr * 0.28 + open * nr * 0.25;
    R.px(nx + i, y1, P.gold[3]); R.px(nx + i, y2, P.teal[3]);
    if (Math.abs((i * 2) % 3) < 0.5 && open < 0.4) R.line(nx + i, y1, nx + i, y2, P.blue[3]);
  }
  // ribosomes around the nucleus
  const ribo = [0.3, 1.4, 2.6, 3.9, 5.0].map(a => [nx + Math.cos(a + c.ph) * (nr + 6), ny + Math.sin(a + c.ph) * (nr + 6)]);
  for (const [x, y] of ribo) { R.disc(x, y, 2.2, P.lav[0]); R.px(x - 1, y - 1, P.lav[1]); }
  return { nx, ny, nr, mito, ribo };
}

function drawBuild(R, c, geo, t, s) {
  // mRNA copies leave the nucleus, protein chains grow from ribosomes, ATP diamonds feed them
  const k = s.build; if (k <= 0) return null;
  const rT = t - B.build[0];
  for (let i = 0; i < 6; i++) { const u = ((rT * 0.9 + i / 6) % 1), [rx, ry] = geo.ribo[i % 5], x = lerp(geo.nx, rx, u), y = lerp(geo.ny, ry, u); if (rT > 0.5 && k > 0.2) R.rect(x - 1, y, 3, 1, P.green[2]); }
  let tip = null;
  geo.ribo.forEach(([x, y], j) => {
    const len = Math.min(26, Math.max(0, (rT - 1.0 - j * 0.15) * 9)) * (k > 0.05 ? 1 : 0.6), a = Math.atan2(y - geo.ny, x - geo.nx);
    for (let i = 0; i < len; i += 2) { const xx = x + Math.cos(a) * i + Math.sin(i / 3 + t * 5) * 2, yy = y + Math.sin(a) * i - Math.cos(i / 3 + t * 5) * 2; R.disc(xx, yy, 1.2, (i / 2) % 2 ? P.green[2] : P.green[1]); if (j === 1) tip = [xx, yy]; }
  });
  if (k > 0.25 && rT > 1.6) for (let i = 0; i < 10; i++) {
    const [mx, my] = geo.mito[i % 3], [rx, ry] = geo.ribo[(i * 2) % 5], u = ((rT * 1.6 + i / 10) % 1);
    if (bayer(i, 3) > k) continue;
    const x = lerp(mx, rx, u), y = lerp(my, ry, u);
    R.px(x, y - 1, P.gold[4]); R.px(x - 1, y, P.gold[3]); R.px(x + 1, y, P.gold[3]); R.px(x, y + 1, P.gold[2]); R.px(x, y, P.gold[4]);
  }
  return tip;
}

function remap(R, map, amt, fromY = 0, spread = 0) {
  if (amt <= 0) return;
  const b = R.b;
  for (let y = 0; y < H; y++) { const a = spread ? cl(amt * 1.7 - (y - fromY) / spread) : amt; if (a <= 0) continue; for (let x = 0; x < W; x++) { const i = y * W + x, m = map.get(b[i]); if (m !== undefined && bayer(x, y) < a) b[i] = m; } }
}
const ALIEN = new Map([[P.skin[4], P.teal[4]], [P.skin[3], P.teal[3]], [P.red[3], P.teal[3]], [P.red[4], P.teal[4]], [P.skin[2], P.teal[2]], [P.skin[1], P.teal[1]], [P.red[1], P.teal[1]], [P.bone[2], P.teal[4]], [P.bone[1], P.teal[2]]]);
const HEAT = new Map([[P.teal[4], P.red[4]], [P.teal[3], P.red[3]], [P.teal[2], P.red[2]], [P.teal[1], P.red[1]], [P.skin[4], P.red[4]], [P.skin[3], P.red[3]], [P.skin[2], P.red[2]], [P.gold[3], P.red[3]], [P.gold[4], P.red[4]], [P.blue[1], P.red[1]], [P.blue[2], P.red[2]]]);
const DIM = new Map(Object.values(P).flatMap(r => r.map((c, i) => [c, r[Math.max(0, i - 1)]])));

// the full world at story time t (st = state time: during "back" it runs the hypothetical in reverse)
export function drawWorld(t, out) {
  if (!STATIC) STATIC = buildStatic();
  const R = new Ras(); R.b.set(STATIC);
  let st = t, rev = 0;
  if (t >= B.freeze[0] && t < B.freeze[1]) st = B.freeze[0] - 0.01;
  if (t >= B.back[0] && t < B.back[1]) { rev = (t - B.back[0]) / (B.back[1] - B.back[0]); st = lerp(B.freeze[0] - 0.01, B.what[0], rev); }
  const hyp = st >= B.what[0] && st < B.freeze[0] && t < B.back[1];
  const real = !hyp;
  const tags = {};
  // blood keeps flowing
  for (let i = 0; i < 22; i++) { const x = ((i * 37 + st * 46) % (W + 20)) - 10, y = vesY(x) + Math.sin(i * 2.3) * 4; R.ellipse(x, y, 4.2, 2.6, 0.2 * Math.sin(i), P.red[2], P.red[1]); R.px(x, y, P.red[3]); }
  // water molecules jitter with temperature
  const h = hyp ? heatAmt(st) : 0, rw = rng(31);
  for (let i = 0; i < 140; i++) { const x0 = rw() * W, y0 = 245 + rw() * 225, j = 0.4 + 3.2 * h; R.px(x0 + Math.sin(st * (9 + i % 7) + i) * j, y0 + Math.cos(st * (11 + i % 5) + i * 2) * j, P.blue[3]); }
  // battery charge bars
  const bars = hyp ? 4 : batteryBars(st), low = bars <= 1;
  for (let i = 0; i < 4; i++) R.rect(140 + i * 21, 117, 17, 14, i < bars ? (low ? (Math.floor(t * 6) % 2 ? P.red[2] : P.red[1]) : hyp ? P.gold[3] : P.green[2]) : P.metal[1]);
  tags.battery = [BATT.x, BATT.y + 12];
  // cells
  const s0 = { alien: hyp ? alienAmt(st) : 0, glow: 0, unzip: 0, build: 0 };
  let tip = null;
  for (const c of CELLS) {
    const s = { ...s0 };
    s.glow = (st > B.signal[0] + 0.8 && st < B.stall[1]) || hyp ? 1 : 0;
    if (c.id === 'B') { s.unzip = st >= B.build[0] && st < B.stall[1] ? sm((st - B.build[0]) / 0.6) : 0; s.build = hyp ? 1 : buildAmt(st); }
    if (hyp) { s.unzip = 1; s.build = 1; }
    const g = drawCell(R, c, st, s);
    if (s.build > 0) { const tp = drawBuild(R, c, g, hyp ? st - B.what[0] + B.build[0] + 2 : st, s); if (c.id === 'B') tip = tp; }
    tags['cell' + c.id] = [c.x + c.r * 0.6, c.y - c.r * 0.6];
    if (c.id === 'B') { tags.dna = [g.nx, g.ny]; tags.atp = g.mito[1]; tags.cell = [c.x + c.r * 0.7, c.y - c.r * 0.5]; }
  }
  tags.chain = tip || tags.cell;
  // signal sparks: battery -> nuclei
  const rate = hyp ? 0 : signalRate(st);
  if (rate > 0) for (let i = 0; i < 18; i++) {
    const birth = Math.floor(st * rate) - i, tb = birth / rate, u = (st - tb) / 0.9; if (u < 0 || u > 1 || tb < B.signal[0]) continue;
    const c = CELLS[((birth % 3) + 3) % 3];
    for (let k = 9; k >= 0; k--) { const [x, y] = sparkPath(c, Math.max(0, u - k * 0.025)); if (k) R.disc(x, y, k < 4 ? 1.2 : 0.7, k < 4 ? P.gold[3] : P.gold[2]); else { R.disc(x, y, 2.2, P.gold[3]); R.disc(x, y, 1.2, P.gold[4]); } }
  }
  tags.spark = sparkPath(CELLS[0], 0.5);
  // "se tivesse energia": a flood of energy pours down, cells change, then heat and boiling
  if (hyp) {
    const f = floodAmt(st), rf = rng(5);
    for (let i = 0; i < 420 * f; i++) { const x = rf() * W, sp = 160 + rf() * 140, y = TOP - 30 + ((rf() * 500 + st * sp) % 360); R.px(x, y, P.gold[4]); R.px(x, y - 1, P.gold[3]); R.px(x, y - 2, P.gold[2]); }
    remap(R, ALIEN, alienAmt(st), TOP, 260);
    remap(R, HEAT, h * 0.75);
    // vapour bubbles: born from 21.6, grow, rise, pop
    const rb = rng(77), n = Math.floor(cl((st - 21.4) / 2.5) * 34);
    for (let i = 0; i < n; i++) {
      const x = 20 + rb() * 320, y0 = 260 + rb() * 200, tb = 21.4 + i * 0.07, a = st - tb; if (a < 0) continue;
      const life = (a % 1.1) / 1.1, r = 1 + life * 6, y = y0 - life * 26;
      R.ring(x, y, r, P.bone[3], 1.2); R.disc(x - r * 0.3, y - r * 0.3, Math.max(0.6, r * 0.25), P.bone[3]);
      if (i === 3) tags.bubble = [x, y];
    }
    tags.bubble = tags.bubble || [230, 380];
  }
  // dead watch: smoke from the case
  if (t >= B.dead[0]) {
    const rs = rng(9);
    for (let i = 0; i < 16; i++) { const ph = ((t - B.dead[0]) * 0.8 + i / 16) % 1, x = 130 + rs() * 100 + Math.sin(i + t * 2) * 8 * ph, y = 92 - ph * 70, r = 3 + ph * 9; R.disc(x, y, r, ph < 0.5 ? P.metal[3] : P.metal[2], 0.55 * (1 - ph)); }
  }
  // stalled cell: darker
  if (real && st >= B.stall[0] && st < B.battery[0] + 0.6) { const k = sm((st - B.stall[0]) / 0.6) * 0.5; const c = CELLS[1]; for (let y = c.y - 50; y < c.y + 50; y++) for (let x = c.x - 50; x < c.x + 50; x++) { const i = y * W + x, d = Math.hypot(x - c.x, y - c.y); if (d < c.r + 12 && bayer(x, y) < k) R.b[i] = DIM.get(R.b[i]) ?? R.b[i]; } }
  if (t >= B.freeze[0] && t < B.freeze[1]) { const k = Math.min(1, (t - B.freeze[0]) / 0.2); remap(R, DIM, k); remap(R, DIM, k * 0.85); }
  out.world = R.b; out.tags = tags; out.heat = h; out.rev = rev;
  return out;
}

// ---------- 2D camera ----------
const CAM = [
  [6.4, 180, 250, 1.9], [8.4, 180, 312, 1.0], [11.6, 182, 300, 1.12], [12.6, 196, 300, 2.4], [16.8, 196, 300, 2.4],
  [17.7, 180, 220, 1.45], [18.7, 180, 316, 1.0], [24.0, 180, 316, 1.12], [27.0, 180, 316, 1.12], [28.0, 180, 290, 1.15], [29.4, 180, 200, 1.6], [30.0, 180, 124, 3.2],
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
