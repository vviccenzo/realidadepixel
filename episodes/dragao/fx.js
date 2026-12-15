// Reel cut FX: 3D-phase effects, the 2D cross-section switch, tiny labels, VCR pill, transitions, the one number, end card.
import { C, RAMPS, bayer } from '../../common/palette.js';
import { rect, text } from '../../common/hud.js';
import { textWidth } from '../../common/font.js';
import { B } from './timeline.js';
import { tempAt } from './xsection.js';
import { render2D } from './explain2d.js';

const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const in2D = t => t >= B.ex.escada[0] && t < B.ex.loop[0];
const inCard = t => false;

// ---------- 3D phase ----------
const disc = (ctx, x, y, r, col, dith = 1) => { for (let yy = -r; yy <= r; yy++) for (let xx = -r; xx <= r; xx++) if (xx * xx + yy * yy <= r * r && (dith >= 1 || bayer(x + xx, y + yy) < dith)) rect(ctx, x + xx, y + yy, 1, 1, col); };
function rngf(seed) { let s = seed >>> 0; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); }
export function drawFX(ctx, t, mech) {
  // morph: a gold/teal energy ring expands from the chest (local, never full screen)
  if (t >= B.morph[0] - 0.05 && t < B.morph[1] + 0.25) {
    const c = mech.project('chestH'), u = cl((t - B.morph[0] + 0.05) / 0.5);
    if (c.z <= 1) for (let k = 0; k < 2; k++) { const r = Math.round(10 + u * 90 - k * 18); if (r > 2) ring(ctx, c.x, c.y, r, k ? RAMPS.gold[3] : RAMPS.teal[4], 0.9 * (1 - u)); }
  }
  // feet touch: small dust puffs at the feet
  const F = B.fall;
  if (t >= F.touch && t < F.touch + 0.6) { const p = mech.project('dknee'), a = t - F.touch; if (p.z <= 1) for (let i = 0; i < 8; i++) disc(ctx, Math.round(p.x - 60 + i * 17), Math.round(p.y + 40 - a * 20), Math.round(4 + a * 22), RAMPS.metal[2], 0.5 * (1 - a / 0.6)); }
  // bone shards flying from the knee at the crack
  if (t >= F.crack && t < F.crack + 0.6) { const p = mech.project('dknee'), a = t - F.crack, r = rngf(9); if (p.z <= 1) for (let i = 0; i < 18; i++) { const ang = r() * Math.PI * 2, sp = 60 + r() * 140; disc(ctx, Math.round(p.x + Math.cos(ang) * sp * a), Math.round(p.y + Math.sin(ang) * sp * a + 200 * a * a), 1 + (i % 2), RAMPS.bone[3]); } }
  // impact: dust wall rolling out from under the body, debris arcs, power flicker (windows) handled by the dark pulses
  if (t >= F.slam1 && t < Math.min(F.slam1 + 2.4, B.ex.massa[0])) {
    const a = t - F.slam1, m = mech.project('dmid'), r = rngf(3);
    for (let i = 0; i < 30; i++) { const side = i % 2 ? 1 : -1, k = (i >> 1) / 15, x = m.x + side * (20 + k * 30 + a * (90 + k * 120)), y = m.y + 30 - k * 26 - a * 14 + Math.sin(i * 1.7) * 6;
      disc(ctx, Math.round(x), Math.round(y), Math.round(7 + a * 16 + k * 6), i % 3 ? RAMPS.metal[2] : RAMPS.hair[2], 0.6 * cl(1 - a / 2.4)); }
    for (let i = 0; i < 46; i++) { const ang = -Math.PI * (0.1 + 0.8 * r()), sp = 70 + r() * 230, x = m.x + Math.cos(ang) * sp * a, y = m.y + 20 + Math.sin(ang) * sp * a + 300 * a * a; if (a < 1.4) disc(ctx, Math.round(x), Math.round(y), 1 + Math.round(r() * 2), i % 4 ? RAMPS.metal[3] : RAMPS.bone[2]); }
  }
  // closing: dithered fade to ink with the handle (no hard stop)
  if (t >= B.out[0]) { const u = cl((t - B.out[0]) / (B.out[1] - B.out[0] - 0.08)); for (let y = 0; y < 640; y++) for (let x = 0; x < 360; x++) if (bayer(x, y) < u) rect(ctx, x, y, 1, 1, C.ink); }
}
function ring(ctx, x, y, r, col, dith) { for (let a = 0; a < Math.PI * 2; a += 0.6 / r) for (let w = 0; w < 3; w++) { const px = Math.round(x + Math.cos(a) * (r - w)), py = Math.round(y + Math.sin(a) * (r - w)); if (bayer(px, py) < dith) rect(ctx, px, py, 1, 1, col); } }
function steam(ctx, p, t, k, col, hgt) {
  if (!p || p.z > 1 || k <= 0) return;
  for (let i = 0; i < 12; i++) {
    const ph = ((t * 0.9 + i * 0.13) % 1), x = p.x + Math.round(Math.sin(i * 2.1 + t * 3) * (3 + ph * 10)), y = p.y - Math.round(ph * hgt), r = 2 + Math.round(ph * 5);
    for (let yy = -r; yy <= r; yy++) for (let xx = -r; xx <= r; xx++) if (xx * xx + yy * yy <= r * r && bayer(x + xx, y + yy) < 0.7 * (1 - ph) * k) rect(ctx, x + xx, y + yy, 1, 1, col);
  }
}

// ---------- reel frame ----------
export function worldMode(t) { return inCard(t) ? 'card' : in2D(t) ? '2d' : '3d'; }
let last2D = null;
export function drawWorld2D(ctx, t) { last2D = render2D(ctx, t); }

function outlined(ctx, s, x, y, col, sc = 1) {
  for (const [dx, dy] of [[-1, 0], [1, 0], [0, -1], [0, 1], [-1, -1], [1, 1], [-1, 1], [1, -1]]) text(ctx, s, x + dx, y + dy, C.ink, sc);
  text(ctx, s, x, y, col, sc);
}
function lineTo(ctx, x0, y0, x1, y1, col, u = 1) {
  const n = Math.ceil(Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0)) * u);
  const N = Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0)) || 1;
  for (let i = 0; i <= n; i++) { const x = Math.round(x0 + (x1 - x0) * i / N), y = Math.round(y0 + (y1 - y0) * i / N); rect(ctx, x, y, 1, 1, col); }
}
// label: a framed box at a fixed spot in the safe area, a leader line from the part to the box
function tag(ctx, tg, t, p) {
  const age = t - tg.t0, left = tg.t1 - t, sc = 2, w = textWidth(tg.text, sc), bw = w + 10, bh = 22, [bx, by] = tg.box;
  if (left < 0.12 && bayer(bx, by) > left / 0.12) return;
  const u = cl(age / 0.16);
  if (p) { const ex = p[0] < bx ? bx : p[0] > bx + bw ? bx + bw : Math.round(p[0]), ey = p[1] < by ? by : by + bh;
    rect(ctx, p[0] - 2, p[1] - 2, 5, 5, C.ink); rect(ctx, p[0] - 1, p[1] - 1, 3, 3, C.white);
    lineTo(ctx, p[0] + 1, p[1] + 1, ex + 1, ey + 1, C.ink, u); lineTo(ctx, p[0], p[1], ex, ey, C.white, u); }
  if (u < 1) return;
  rect(ctx, bx - 1, by - 1, bw + 2, bh + 2, C.cream); rect(ctx, bx, by, bw, bh, C.ink);
  const n = Math.ceil(tg.text.length * cl((age - 0.16) / 0.22));
  text(ctx, tg.text.slice(0, n), bx + 5, by + 4, C.white, sc);
}
// big centred lines; each line may have its own start time; 'burst' = pop + shake
function titles(ctx, t, T) {
  const cols = { white: C.white, gold: RAMPS.gold[3], red: RAMPS.red[3], cream: C.cream, teal: RAMPS.teal[3] };
  for (const TI of T.TITLES || []) {
    if (t < TI.t0 || t >= TI.t1) continue;
    let y = TI.y; const age = t - TI.t0;
    for (const [str, sc0, col, at] of TI.lines) {
      const t0 = at ?? TI.t0, h = 7 * sc0 + 8;
      if (t >= t0) { const pop = t - t0 < 0.07 ? 1 : 0, sc = sc0 + pop, w = textWidth(str, sc);
        let x = 180 - Math.round(w / 2) - 27, yy = y - pop * 3;   // centred in the safe width (x 4..306)
        if (TI.burst) { const k = Math.max(0, 1 - age / 0.4); x += Math.round(Math.sin(t * 97) * 4 * k); yy += Math.round(Math.sin(t * 83) * 4 * k); }
        x = Math.max(8, Math.min(302 - w, x));
        for (let dx = -2; dx <= 2; dx++) for (let dy = -2; dy <= 2; dy++) if (dx || dy) text(ctx, str, x + dx, yy + dy, C.ink, sc);
        if (TI.burst) for (let dx = -1; dx <= 1; dx++) text(ctx, str, x + dx, yy + 3, RAMPS.red[1], sc);
        text(ctx, str, x, yy, cols[col], sc); }
      y += h;
    }
  }
}
function icon(ctx, kind, x, y, col) {
  const tri = (x0, dir) => { for (let i = 0; i < 6; i++) rect(ctx, dir > 0 ? x0 + i : x0 + 5 - i, y + i, 1, 13 - i * 2, col); };
  if (kind === 'play') tri(x, 1);
  if (kind === 'ff') { tri(x, 1); tri(x + 6, 1); }
  if (kind === 'rw') { tri(x, -1); tri(x + 6, -1); }
  if (kind === 'pause') { rect(ctx, x, y, 4, 13, col); rect(ctx, x + 7, y, 4, 13, col); }
}
function pill(ctx, P, t) {
  const blink = P.icon === 'rw' || P.icon === 'ff' ? (Math.floor(t * 4) % 2 ? 1 : 0.6) : 1;
  const x = 12, y = 96, col = blink === 1 ? C.white : C.cream;
  for (const [dx, dy] of [[-1, 0], [1, 0], [0, -1], [0, 1]]) icon(ctx, P.icon, x + dx, y + dy, C.ink);
  icon(ctx, P.icon, x, y, col);
  outlined(ctx, P.text, x + (P.icon === 'play' || P.icon === 'pause' ? 14 : 20), y, col, 2);
  if (P.temp) outlined(ctx, tempAt(t) + ' °C', x, y + 20, tempAt(t) > 60 ? RAMPS.red[3] : RAMPS.gold[3], 2);
}
// chunky pixel zoom about a point (transitions)
function pixelZoom(ctx, cx, cy, f) {
  if (f <= 1.01) return;
  const src = ctx.getImageData(0, 0, 360, 640), s = new Uint32Array(src.data.buffer), out = ctx.createImageData(360, 640), d = new Uint32Array(out.data.buffer);
  const q = Math.max(1, Math.round(f * 0.9));
  for (let y = 0; y < 640; y++) for (let x = 0; x < 360; x++) {
    const sx = Math.floor((Math.floor(x / q) * q - cx) / f + cx), sy = Math.floor((Math.floor(y / q) * q - cy) / f + cy);
    d[y * 360 + x] = sx >= 0 && sx < 360 && sy >= 0 && sy < 640 ? s[sy * 360 + sx] : s[0];
  }
  ctx.putImageData(out, 0, 0);
}
function vhs(ctx, t, k) {
  const src = ctx.getImageData(0, 0, 360, 640), s = new Uint32Array(src.data.buffer), d = new Uint32Array(s.length);
  for (let y = 0; y < 640; y++) { const off = Math.round(k * (Math.sin(y * 0.05 + t * 40) * 3 + (Math.sin(y * 0.9 + t * 70) > 0.96 ? 14 : 0))); for (let x = 0; x < 360; x++) d[y * 360 + x] = s[y * 360 + Math.min(359, Math.max(0, x + off))]; }
  src.data.set(new Uint8ClampedArray(d.buffer)); ctx.putImageData(src, 0, 0);
  for (let y = Math.floor(t * 300) % 640, i = 0; i < 3; i++, y = (y + 211) % 640) rect(ctx, 0, y, 360, 1, C.cream);
}
function bigNumber(ctx, t, T) {
  const cols = { white: C.white, gold: RAMPS.gold[3], red: RAMPS.red[3], cream: C.cream };
  let y = 176;
  T.BIG.forEach(([small, big, col, sc], i) => {
    const t0 = B.freeze[0] + 0.2 + i * 0.65;
    if (t >= t0) {
      const pop = t - t0 < 0.08 ? 1.25 : 1;
      if (big) { outlined(ctx, small, 180 - Math.round(textWidth(small, 2) / 2), y, C.cream, 2); outlined(ctx, big, 180 - Math.round(textWidth(big, sc) / 2), y + 20, cols[col], Math.round(sc * pop)); }
      else outlined(ctx, small, 180 - Math.round(textWidth(small, sc) / 2), y + 8, cols[col], sc);
    }
    y += big ? 22 + 8 * sc + 26 : 30;
  });
}
function endCard(ctx, t, T) {
  rect(ctx, 0, 0, 360, 640, C.ink);
  const u = cl((t - B.end[0]) / 0.4);
  if (u < 1) for (let y = 0; y < 640; y++) for (let x = 0; x < 360; x++) if (bayer(x, y) > u) rect(ctx, x, y, 1, 1, C.bg);
  const [a, b, h] = T.END;
  text(ctx, a, 180 - Math.round(textWidth(a, 2) / 2), 270, C.lav, 2);
  text(ctx, b, 180 - Math.round(textWidth(b, 2) / 2), 290, C.lav, 2);
  text(ctx, h, 180 - Math.round(textWidth(h, 3) / 2), 330, C.white, 3);
}

export function drawReel(ctx, t, mech, T) {
  if (t >= B.ff[0] && t < B.ff[1]) vhs(ctx, t, 1 - Math.abs((t - B.ff[0]) / (B.ff[1] - B.ff[0]) * 2 - 1) * 0.4);
  for (const tg of T.TAGS) {
    if (t < tg.t0 || t >= tg.t1) continue;
    const q = mech.project(tg.at[1]); tag(ctx, tg, t, q.z <= 1 && q.x > -20 && q.x < 380 && q.y > -20 && q.y < 660 ? [q.x, q.y] : null);
  }
  for (const P of T.PILLS) if (t >= P.t0 && t < P.t1) pill(ctx, P, t);
  titles(ctx, t, T);
}
