// 2D layer on the same pixel grid: primitives, layout solver, banners, callouts, HUD, budget, legend,
// gauge, gap panel, verdict stamp. Every element is drawn with integer fillRects only.
import { C, RAMPS, FLOW_TYPES, bayer, PALETTE } from './palette.js';
import { drawText, textWidth } from './font.js';
import { W, H, SAFE, popScale, clamp, fmt } from './core.js';

export const rect = (ctx, x, y, w, h, col) => { ctx.fillStyle = col; ctx.fillRect(Math.round(x), Math.round(y), Math.round(w), Math.round(h)); };
export function line(ctx, x0, y0, x1, y1, col, dash = 0, off = 0) {
  x0 = Math.round(x0); y0 = Math.round(y0); x1 = Math.round(x1); y1 = Math.round(y1);
  ctx.fillStyle = col;
  const dx = Math.abs(x1 - x0), dy = -Math.abs(y1 - y0), sx = x0 < x1 ? 1 : -1, sy = y0 < y1 ? 1 : -1;
  let err = dx + dy, n = 0;
  for (;;) {
    if (!dash || ((n + off) % (dash * 2) + dash * 2) % (dash * 2) < dash) ctx.fillRect(x0, y0, 1, 1);
    if (x0 === x1 && y0 === y1) break;
    const e2 = 2 * err; if (e2 >= dy) { err += dy; x0 += sx; } if (e2 <= dx) { err += dx; y0 += sy; } n++;
  }
}
export function disc(ctx, cx, cy, r, col) { ctx.fillStyle = col; for (let y = -r; y <= r; y++) { const w = Math.floor(Math.sqrt(r * r - y * y + r * 0.8)); ctx.fillRect(cx - w, cy + y, w * 2 + 1, 1); } }
export const text = (ctx, s, x, y, col, sc = 1, b = false) => drawText(ctx, s, x, y, col, sc, b);

// ---------- background ----------
export function makeBackground(ctx) {
  const img = ctx.createImageData(W, H), d = img.data, st = [[0, RAMPS.ink[0]], [0.4, RAMPS.ink[1]], [1, RAMPS.ink[2]]].map(([a, h]) => [a, [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)]]);
  for (let y = 0; y < H; y++) {
    const v = y / (H - 1); let k = v > st[1][0] ? 1 : 0; const u = (v - st[k][0]) / (st[k + 1][0] - st[k][0]);
    for (let x = 0; x < W; x++) { const p = u > bayer(x, y) ? st[k + 1][1] : st[k][1], i = (y * W + x) * 4; d[i] = p[0]; d[i + 1] = p[1]; d[i + 2] = p[2]; d[i + 3] = 255; }
  }
  return img;
}
function mulberry32(a) { return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const PARTS = (() => { const r = mulberry32(1213); return Array.from({ length: 90 }, () => ({ x: r() * W, y: r() * H, vy: 2 + r() * 7, vx: (r() - 0.5) * 3, ph: r() * 6.28, big: r() < 0.2, c: r() < 0.7 ? C.pDim : C.p })); })();
export function drawParticles(ctx, t) {
  for (const p of PARTS) {
    const x = ((p.x + p.vx * t) % W + W) % W, y = ((p.y - p.vy * t) % H + H) % H;
    if (Math.sin(t * 1.7 + p.ph) < -0.6) continue;
    rect(ctx, Math.floor(x), Math.floor(y), p.big ? 2 : 1, p.big ? 2 : 1, p.c);
  }
}
export function drawShellOutline(ctx, mask, amount) {
  if (amount <= 0) return;
  const m = (x, y) => x >= 0 && y >= 0 && x < W && y < H && mask[((H - 1 - y) * W + x) * 4 + 3] > 0;
  ctx.fillStyle = C.lav;
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    if (!m(x, y)) continue;
    if ((!m(x - 1, y) || !m(x + 1, y) || !m(x, y - 1) || !m(x, y + 1)) && (amount >= 1 || bayer(x, y) < amount)) ctx.fillRect(x, y, 1, 1);
  }
}

// ---------- layout solver: no 2D element may cover another or the part it describes ----------
export class Layout {
  constructor() { this.boxes = []; }
  reserve(b) { if (b) this.boxes.push(b); }
  static hit(a, b) { return a.x < b.x + b.w && a.x + a.w > b.x && a.y < b.y + b.h && a.y + a.h > b.y; }
  free(b, extra = []) {
    extra = extra.concat(this.anchorBoxes || []);
    if (b.x < SAFE.x0 || b.y < SAFE.y0 || b.x + b.w > SAFE.x1 || b.y + b.h > SAFE.y1) return false;
    return !this.boxes.some(o => Layout.hit(b, o)) && !extra.some(o => o && Layout.hit(b, o));
  }
  place(w, h, cands, protect = []) {
    for (const [x, y] of cands) { const b = { x: Math.round(x), y: Math.round(y), w, h }; if (this.free(b, protect)) { this.boxes.push(b); return b; } }
    return null;
  }
}
const pad = b => b && ({ x: b.x - 2, y: b.y - 2, w: b.w + 4, h: b.h + 4 });

// ---------- popped drawing through an offscreen canvas (nearest-neighbour scaling) ----------
const off = document.createElement('canvas'), offCtx = off.getContext('2d');
export function popDraw(ctx, s, w, h, cx, cy, fn, rot = 0) {
  if (s <= 0 || !ctx) return;
  off.width = w; off.height = h; offCtx.imageSmoothingEnabled = false; offCtx.clearRect(0, 0, w, h); fn(offCtx);
  ctx.imageSmoothingEnabled = false;
  if (!rot && s === 1) { ctx.drawImage(off, Math.round(cx - w / 2), Math.round(cy - h / 2)); return; }
  const sw = Math.round(w * s), sh = Math.round(h * s);
  ctx.save(); ctx.translate(Math.round(cx), Math.round(cy)); if (rot) ctx.rotate(rot);
  ctx.drawImage(off, 0, 0, w, h, -Math.round(sw / 2), -Math.round(sh / 2), sw, sh); ctx.restore();
}

// ---------- banners ----------
function stripedCap(c, x, y, h) { rect(c, x, y, 6, h, C.cream); for (let i = 0; i < 6; i += 2) rect(c, x + i, y, 1, h, C.red); rect(c, x, y, 6, 1, C.goldD); rect(c, x, y + h - 1, 6, 1, C.goldD); }
export function titleBanner(ctx, B, t, L) {
  const s = popScale(t, B.t0, B.t1); if (!s) return;
  const lw = Math.max(...B.lines.map(l => textWidth(l[0], 2))), pw = lw + 18, ph = B.lines.length * 22 + 10;
  const subW = B.sub ? textWidth(B.sub, 2) + 12 : 0, w = Math.max(pw + 12, subW + 4), h = ph + (B.sub ? 30 : 4);
  const cx = 155, cy = B.cy ?? 300, ox = Math.round((w - pw - 12) / 2);
  L.reserve({ x: cx - w / 2, y: cy - h / 2, w, h });
  popDraw(ctx, s, w, h, cx, cy, c => {
    rect(c, ox + 6, 2, pw, ph, C.goldD); rect(c, ox + 7, 3, pw - 2, ph - 2, C.gold); rect(c, ox + 9, 5, pw - 6, ph - 6, C.cream);
    stripedCap(c, ox, 6, ph - 8); stripedCap(c, ox + pw + 6, 6, ph - 8);
    B.lines.forEach(([txt, key], i) => { const tw = textWidth(txt, 2), x = ox + 6 + Math.round((pw - tw) / 2), y = 11 + i * 22; text(c, txt, x + 1, y + 1, C.creamS, 2, true); text(c, txt, x, y, key ? C.red : C.ink, 2, true); });
    if (B.sub && t >= (B.subT ?? B.t0)) { const sx = Math.round((w - subW) / 2), sy = ph + 4; rect(c, sx, sy, subW, 24, C.redD); rect(c, sx, sy, subW, 23, C.red); text(c, B.sub, sx + 6, sy + 5, C.cream, 2, true); }
  });
}
export function chapterBanner(ctx, ch, t0, t1, t, L) {
  const s = popScale(t, t0, t1); if (!s) return;
  const tw = textWidth(ch.q, 2), w = tw + 40, h = 28, x0 = 6, y0 = 68;
  L.reserve({ x: x0, y: y0, w, h });
  popDraw(ctx, s, w, h, x0 + w / 2, y0 + h / 2, c => {
    rect(c, 12, 3, w - 12, h - 6, C.goldD); rect(c, 13, 4, w - 14, h - 8, C.cream);
    rect(c, w - 5, 4, 4, h - 8, C.red); rect(c, w - 3, 4, 1, h - 8, C.cream);
    disc(c, 13, 14, 12, C.redD); disc(c, 13, 13, 12, C.red); disc(c, 13, 13, 9, C.coral);
    text(c, String(ch.n), 9, 7, C.cream, 2, true);
    text(c, ch.q, 31, 7, C.ink, 2, true);
  });
}

// ---------- callouts (cream box, 1px leader, square marker that tracks the part) ----------
export function callout(ctx, Lb, t, mech, L) {
  const s = popScale(t, Lb.t0, Lb.t1); if (!s) return;
  const p = mech.project(Lb.anchor); if (p.z > 1) return;
  const tw = Math.max(textWidth(Lb.title, 2), textWidth(Lb.sub || '', 1)), w = tw + 8, h = Lb.sub ? 30 : 20;
  const partBox = Lb.part ? mech.screenBox(mech.anchors[Lb.part] || mech[Lb.part]) : null;
  const protect = [{ x: p.x - 10, y: p.y - 10, w: 20, h: 20 }];
  if (partBox && partBox.w * partBox.h < W * H * 0.2) protect.push(pad(partBox));
  const cands = [];
  for (const d of [26, 44, 64]) cands.push([p.x + d, p.y - h - d * 0.6], [p.x - w - d, p.y - h - d * 0.6], [p.x + d, p.y + d * 0.5], [p.x - w - d, p.y + d * 0.5]);
  for (let k = 0; k < 14; k++) for (const sgn of [1, -1]) { cands.push([6, p.y - h / 2 + sgn * k * 18]); cands.push([SAFE.x1 - w - 2, p.y - h / 2 + sgn * k * 18]); }
  let b = L.place(w, h, cands, protect);
  if (!b) b = L.place(w, h, cands, [protect[0]]);
  if (!b) return;
  if (s >= 0.95) {
    const ex = clamp(p.x, b.x, b.x + w - 1), ey = p.y < b.y ? b.y : (p.y > b.y + h ? b.y + h - 1 : (p.x < b.x ? b.y + h / 2 : b.y + h / 2));
    const ex2 = p.x < b.x ? b.x : (p.x > b.x + w ? b.x + w - 1 : ex);
    line(ctx, ex2, Math.round(ey), p.x, p.y, C.cream);
    rect(ctx, p.x - 2, p.y - 2, 5, 5, C.ink); rect(ctx, p.x - 1, p.y - 1, 3, 3, C.cream);
  }
  popDraw(ctx, s, w, h, b.x + w / 2, b.y + h / 2, c => {
    rect(c, 0, 0, w, h, C.ink); rect(c, 1, 1, w - 2, h - 2, C.cream); rect(c, 1, h - 2, w - 2, 1, C.creamS);
    text(c, Lb.title, 4, 4, C.ink, 2);
    if (Lb.sub) text(c, Lb.sub, 4, 20, C.redD, 1);
  });
}
export function infoBox(ctx, I, t, L) {
  const s = popScale(t, I.t0, I.t1); if (!s) return;
  const w = Math.max(...I.lines.map(l => textWidth(l, 2))) + 14, h = I.lines.length * 18 + 8;
  const cands = [[6, 102], [6, 132], [SAFE.x1 - w - 2, 102], [6, 300], [6, 360], [6, 420], [SAFE.x1 - w - 2, 420]];
  const b = L.place(w, h, I.pos ? [I.pos, ...cands] : cands); if (!b) return;
  popDraw(ctx, s, w, h, b.x + w / 2, b.y + h / 2, c => {
    rect(c, 0, 0, w, h, C.goldD); rect(c, 1, 1, w - 2, h - 2, C.ink); rect(c, 1, 1, 3, h - 2, C.gold);
    I.lines.forEach((l, i) => text(c, l, 8, 5 + i * 18, i === I.lines.length - 1 ? C.yellow : C.cream, 2));
  });
}

// ---------- HUD ----------
const SEG = { 0: 'abcdef', 1: 'bc', 2: 'abged', 3: 'abgcd', 4: 'fgbc', 5: 'afgcd', 6: 'afgedc', 7: 'abc', 8: 'abcdefg', 9: 'abcdfg' };
function digit7(ctx, d, x, y, on, offc) {
  const segs = { a: [1, 0, 6, 2], b: [7, 1, 2, 7], c: [7, 8, 2, 7], d: [1, 15, 6, 2], e: [0, 8, 2, 7], f: [0, 1, 2, 7], g: [1, 7, 6, 2] };
  for (const k in segs) { const [sx, sy, sw, sh] = segs[k]; rect(ctx, x + sx, y + sy, sw, sh, SEG[d]?.includes(k) ? on : offc); }
}
function pill(ctx, x, y, w, h, fill, border) {
  rect(ctx, x + 2, y, w - 4, h, border); rect(ctx, x, y + 2, w, h - 4, border); rect(ctx, x + 1, y + 1, w - 2, h - 2, border);
  rect(ctx, x + 2, y + 1, w - 4, h - 2, fill); rect(ctx, x + 1, y + 2, w - 2, h - 4, fill);
}
export function drawHUD(ctx, t, T, L) {
  rect(ctx, 0, 0, W, 44, C.ink); rect(ctx, 0, 44, W, 1, C.bg3);
  L.reserve({ x: 0, y: 0, w: W, h: 46 });
  const slow = T.slowAt(t), f = Math.round(slow);
  pill(ctx, 4, 4, 104, 36, C.ink, C.goldD);
  const big = f <= 1 ? 'REAL' : f + 'X', small = f <= 1 ? 'VELOCIDADE' : 'MAIS LENTO';
  text(ctx, big, 56 - Math.round(textWidth(big, 2) / 2), 9, f <= 1 ? C.cream : C.yellow, 2, true);
  text(ctx, small, 56 - Math.round(textWidth(small, 1) / 2), 28, C.creamS, 1);
  const n = T.segmentsAt(t);
  rect(ctx, 114, 9, 54, 26, C.goldD); rect(ctx, 115, 10, 52, 24, C.ink);
  for (let i = 0; i < 7; i++) rect(ctx, 118 + i * 7, 13, 5, 18, i < n ? (i < 2 ? C.red : i < 5 ? C.gold : C.dig) : C.bg3);
  pill(ctx, 174, 4, 130, 36, C.ink, C.grn);
  const D = T.HUD.digits, v = String(T.counterAt(t)).padStart(D, ' '), P = 11, x0 = 239 - Math.round((D * P - 2) / 2);
  for (let i = 0; i < D; i++) digit7(ctx, v[i] === ' ' ? -1 : +v[i], x0 + i * P, 7, C.dig, C.grnD);
  text(ctx, T.HUD.unit, 239 - Math.round(textWidth(T.HUD.unit, 1) / 2), 28, C.dig, 1);
}
// persistent budget bar: have vs need, true ratio
export function drawBudget(ctx, t, T, L) {
  const b = T.budgetAt(t); if (!b) return;
  L.reserve({ x: 0, y: 46, w: W, h: 20 });
  rect(ctx, 0, 46, W, 19, C.bg);
  text(ctx, b.label, 6, 52, C.creamS, 1);
  const x0 = 6 + textWidth(b.label, 1) + 6, x1 = 300, bw = x1 - x0;
  rect(ctx, x0 - 1, 49, bw + 2, 12, C.ink); rect(ctx, x0, 50, bw, 10, C.bg3);
  if (b.need > 0 || b.text) {
    if (b.need > 0) { const fh = Math.max(1, Math.round(bw * clamp(b.have / b.need, 0, 1))); rect(ctx, x0, 50, fh, 10, b.have >= b.need ? C.dig : C.red); }
    const tx = b.text ?? `${fmt(b.have)} / ${fmt(b.need)} ${b.unit}`;
    const tw = textWidth(tx, 1);
    rect(ctx, x1 - tw - 4, 51, tw + 3, 8, C.bg3); text(ctx, tx, x1 - tw - 2, 51, C.cream, 1);
  }
}
export function drawLegend(ctx, types, L) {
  const items = types.map(k => FLOW_TYPES[k]);
  const w = items.reduce((a, it) => a + textWidth(it.name, 1) + 14, 0) + 4, h = 13, x = 4, y = 492;
  L.reserve({ x, y, w, h });
  rect(ctx, x, y, w, h, C.ink);
  let cx = x + 3;
  for (const it of items) { rect(ctx, cx, y + 3, 7, 7, it.c[1]); rect(ctx, cx + 2, y + 5, 3, 3, it.c[2]); text(ctx, it.name, cx + 10, y + 3, C.cream, 1); cx += textWidth(it.name, 1) + 14; }
}
export function drawWatermark(ctx, wm) {
  if (typeof wm === 'string') { text(ctx, wm, 6, 520, C.p, 1); return; }
  // framed handle at a fixed spot (legible on any background)
  const w = textWidth(wm.text, 1); rect(ctx, wm.x - 3, wm.y - 3, w + 6, 13, C.ink); rect(ctx, wm.x - 3, wm.y - 3, w + 6, 1, C.lav); text(ctx, wm.text, wm.x, wm.y, C.cream, 1);
}

// analog gauge inset (rate changes)
export function drawGauge(ctx, t, T, G, L) {
  const s = popScale(t, G.t0, G.t1); if (!s) return;
  const w = 84, h = 70; const b = L.place(w, h, [[SAFE.x1 - w - 2, 400], [6, 400], [SAFE.x1 - w - 2, 320], [6, 320]]); if (!b) return;
  popDraw(ctx, s, w, h, b.x + w / 2, b.y + h / 2, c => {
    rect(c, 0, 0, w, h, C.goldD); rect(c, 1, 1, w - 2, h - 2, C.cream); rect(c, 3, 3, w - 6, h - 6, C.ink);
    const cx = 42, cy = 44, r = 30, [lo, hi] = T.HUD.gaugeLog;
    for (let k = 0; k <= 12; k++) { const a = Math.PI * (1 - k / 12), r0 = k % 4 === 0 ? r - 7 : r - 3; line(c, cx + Math.cos(a) * r0, cy - Math.sin(a) * r0, cx + Math.cos(a) * r, cy - Math.sin(a) * r, k > 9 ? C.red : C.cream); }
    const v = T.counterAt(t), u = clamp((Math.log10(Math.max(1, v)) - lo) / (hi - lo), 0, 1), a = Math.PI * (1 - u);
    line(c, cx, cy, cx + Math.cos(a) * (r - 5), cy - Math.sin(a) * (r - 5), C.yellow); rect(c, cx - 2, cy - 2, 5, 5, C.coral);
    const tx = fmt(v); text(c, tx, cx - Math.round(textWidth(tx, 1) / 2), 52, C.dig, 1);
    text(c, T.HUD.gaugeUnit, cx - Math.round(textWidth(T.HUD.gaugeUnit, 1) / 2), 60, C.creamS, 1);
  });
}

// required vs available, drawn to true ratio (log axis with tick labels when the gap is huge)
export function drawGap(ctx, t, G, L) {
  const s = popScale(t, G.t0, G.t1); if (!s) return;
  const w = 290, h = 250, x0 = 8, y0 = 140;
  L.reserve({ x: x0, y: y0, w, h });
  const grow = clamp((t - G.t0 - 0.2) / 1.2, 0, 1);
  popDraw(ctx, s, w, h, x0 + w / 2, y0 + h / 2, c => {
    rect(c, 0, 0, w, h, C.goldD); rect(c, 1, 1, w - 2, h - 2, C.ink); rect(c, 1, 1, w - 2, 18, C.bg3);
    text(c, G.title, 8, 5, C.cream, 2);
    const ax = 58, ay0 = 210, ay1 = 36;                // axis bottom/top
    const vmax = G.log ? Math.log10(G.max) : G.max, vmin = G.log ? Math.log10(G.min) : 0;
    const Y = v => Math.round(ay0 - (ay0 - ay1) * ((G.log ? Math.log10(v) : v) - vmin) / (vmax - vmin));
    line(c, ax, ay1, ax, ay0, C.creamS);
    for (const tk of G.ticks) { const y = Y(tk); line(c, ax - 3, y, ax, y, C.creamS); line(c, ax + 1, y, w - 10, y, C.bg3, 1, 0); const s2 = fmt(tk); text(c, s2, ax - 6 - textWidth(s2, 1), y - 3, C.creamS, 1); }
    text(c, G.unit, 6, ay1 - 12, C.creamS, 1);
    G.bars.forEach((B, i) => {
      const bx = ax + 26 + i * 104, bw = 54, top = Y(B.value), yv = Math.round(ay0 - (ay0 - top) * grow);
      rect(c, bx, yv, bw, ay0 - yv, B.color === 'red' ? C.red : C.dig);
      rect(c, bx, yv, bw, 2, B.color === 'red' ? C.coral : C.cream);
      const vs = B.label ?? (fmt(B.value) + ' ' + G.unit); text(c, vs, bx + bw / 2 - Math.round(textWidth(vs, 1) / 2), yv - 10, C.cream, 1);
      text(c, B.name, bx + bw / 2 - Math.round(textWidth(B.name, 1) / 2), ay0 + 6, C.cream, 1);
    });
    if (G.ladder) {                                    // x10 steps climbing from the small bar to the big one
      const Ld = G.ladder, lx = ax + 26 + 54 + 25;
      let v = Ld.from;
      Ld.mult.forEach((mlt, i) => {
        const ti = Ld.t0 + i * Ld.step; if (t < ti) return;
        const v2 = v * mlt, ya = Y(v), yb = Y(v2), u = clamp((t - ti) / (Ld.step * 0.7), 0, 1), yc = Math.round(ya + (yb - ya) * u);
        rect(c, lx - 1, yc, 3, ya - yc + 1, C.yellow);
        if (u >= 1) { rect(c, lx - 4, yb, 9, 2, C.yellow); text(c, Ld.labels[i], lx + 6, Math.round((ya + yb) / 2) - 3, C.yellow, 1); }
        v = v2;
      });
    }
    if (grow >= 1 && (!G.ladder || t >= G.ladder.t0 + G.ladder.mult.length * G.ladder.step)) { const r = G.ratioText; text(c, r, w - 12 - textWidth(r, 2), 26, C.yellow, 2, true); }
    if (t >= G.compareT) text(c, G.compare, Math.round(w / 2 - textWidth(G.compare, 1) / 2), ay0 + 22, C.yellow, 1);
  });
}
// verdict stamp: big, on the beat
export function drawVerdict(ctx, t, V, L) {
  const s = popScale(t, V.t0, V.t1); if (!s) return;
  const sc = 6, tw = textWidth(V.word, sc), w = tw + 28, h = 7 * sc + 34;
  const cx = 155, cy = 250;
  L.reserve({ x: cx - w / 2 - 8, y: cy - h / 2 - 8, w: w + 16, h: h + 16 });
  popDraw(ctx, s === 1 ? 1 : s * 1.15, w, h, cx, cy, c => {
    rect(c, 0, 0, w, h, C.red); rect(c, 3, 3, w - 6, h - 6, C.ink); rect(c, 5, 5, w - 10, h - 10, C.red); rect(c, 7, 7, w - 14, h - 14, C.cream);
    for (let y = 7; y < h - 7; y++) for (let x = 7; x < w - 7; x++) if (bayer(x, y) < 0.12) rect(c, x, y, 1, 1, C.creamS);   // worn ink texture
    text(c, V.word, 14 + 2, 14 + 2, C.redD, sc, true); text(c, V.word, 14, 14, C.red, sc, true);
  }, -0.08);
  V.lines.forEach((ln, i) => {
    const ts = popScale(t, V.t0 + 0.5 + i * 0.5, V.t1); if (!ts) return;
    const lw = textWidth(ln, 2) + 12, lh = 22, b = { x: cx - lw / 2, y: cy + h / 2 + 14 + i * 28, w: lw, h: lh };
    L.reserve(b);
    popDraw(ctx, ts, lw, lh, cx, b.y + lh / 2, c => { rect(c, 0, 0, lw, lh, i === 0 ? C.red : C.ink); text(c, ln, 6, 4, i === 0 ? C.cream : C.yellow, 2, true); });
  });
}
