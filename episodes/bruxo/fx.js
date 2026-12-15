// Episode "bruxo" FX: night darkness (glowing pixels survive), flashlight cone, pours, light rays in the eye,
// the ECG strip, the reaction timer, the Watt card, titles, framed tags and the pill.
import { C, RAMPS, bayer, rgbKey } from '../../common/palette.js';
import { rect, text } from '../../common/hud.js';
import { textWidth } from '../../common/font.js';
import { B, sceneAt } from './timeline.js';
import { EYE_C, LAB_X } from './scene.js';

const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), sm = u => { u = cl(u); return u * u * (3 - 2 * u); };
const hex = h => [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)];
const GLOW = new Set([RAMPS.gold[4], RAMPS.gold[3], RAMPS.red[4], RAMPS.teal[4], RAMPS.bone[3]].map(h => rgbKey(...hex(h))));
const INK = hex(RAMPS.ink[0]), INK1 = hex(RAMPS.ink[1]);
const disc = (ctx, x, y, r, col) => { for (let yy = -r; yy <= r; yy++) for (let xx = -r; xx <= r; xx++) if (xx * xx + yy * yy <= r * r + r * 0.5) rect(ctx, x + xx, y + yy, 1, 1, col); };
function outlined(ctx, s, x, y, col, sc = 1) { for (const [dx, dy] of [[-1, 0], [1, 0], [0, -1], [0, 1], [-1, -1], [1, 1], [-1, 1], [1, -1]]) text(ctx, s, x + dx, y + dy, C.ink, sc); text(ctx, s, x, y, col, sc); }
const center = (ctx, s, y, col, sc) => outlined(ctx, s, 153 - Math.round(textWidth(s, sc) / 2), y, col, sc);
function lineTo(ctx, x0, y0, x1, y1, col, u = 1) { const N = Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0)) || 1, n = Math.ceil(N * u); for (let i = 0; i <= n; i++) rect(ctx, Math.round(x0 + (x1 - x0) * i / N), Math.round(y0 + (y1 - y0) * i / N), 1, 1, col); }

function darkAt(S, u) {
  if (S === 'hook') return u < 1.6 ? 0.8 : 0.8 * (1 - sm((u - 1.6) / 0.4));
  if (S === 'ask') return 0.78;
  if (S === 'eyeB') return u < 1.6 ? 0.8 : 0.8 - 0.5 * sm((u - 1.6) / 0.4);
  if (S === 'loop') return 0.82;
  return 0;
}
// darken the frame with an ordered dither; glowing pixels stay; an optional cone (flashlight) stays lit
function darkness(ctx, k, cone) {
  if (k <= 0.01) return;
  const img = ctx.getImageData(0, 0, 360, 640), d = img.data;
  for (let y = 0; y < 640; y++) for (let x = 0; x < 360; x++) {
    const i = (y * 360 + x) * 4; if (GLOW.has(rgbKey(d[i], d[i + 1], d[i + 2]))) continue;
    let kk = k;
    if (cone) { const dx = x - cone.x, dy = y - cone.y, dist = Math.hypot(dx, dy), a = Math.abs(Math.atan2(dy, dx) - cone.a); if (dist < cone.len && a < cone.w) kk = k * Math.max(0.1, a / cone.w) * 0.6; }
    const b = bayer(x, y); if (b < kk) { const c = b < kk * 0.6 ? INK : INK1; d[i] = c[0]; d[i + 1] = c[1]; d[i + 2] = c[2]; }
  }
  ctx.putImageData(img, 0, 0);
}
const P = (mech, n) => mech.project(n);
const PW = (mech, v) => mech.projectPoint(v.x, v.y, v.z);

export function drawFX(ctx, t, mech) {
  const S = sceneAt(t), u = t - B[S][0];
  let cone = null;
  if (S === 'loop' && u > 0.6) { const p = P(mech, 'phoneTip'), m = P(mech, 'mEyeA'), on = Math.floor(t * 20) % 7 ? 1 : 0.85; cone = { x: p.x, y: p.y, a: Math.atan2(m.y - p.y, m.x - p.x), w: 0.3 * on, len: 420 }; }
  darkness(ctx, darkAt(S, u), cone);
  if (cone) for (let k = 0; k < 160; k++) { const r = ((k * 97) % 160) / 160, a = cone.a + (((k * 53) % 100) / 100 - 0.5) * cone.w * 1.6, d = 20 + r * cone.len * 0.8, x = Math.round(cone.x + Math.cos(a) * d), y = Math.round(cone.y + Math.sin(a) * d + Math.sin(t * 2 + k) * 2); if (x >= 0 && x < 360 && y >= 0 && y < 640) rect(ctx, x, y, 1, 1, k % 3 ? RAMPS.bone[1] : RAMPS.bone[3]); }
  if (S === 'fiction') {
    for (let i = 0; i < 3; i++) { const t0 = 0.6 + i * 1.1 + 0.55; if (u > t0 && u < t0 + 0.5) { const f = P(mech, 'flask' + i), c = mech.projectPoint(LAB_X, 1.0, 0), col = [RAMPS.green[2], RAMPS.red[3], RAMPS.lav[2]][i];
      for (let k = 0; k < 6; k++) { const a = ((u - t0) * 2.4 + k / 6) % 1; disc(ctx, Math.round(f.x + (c.x - f.x) * a), Math.round(f.y + (c.y - f.y) * a), 2, col); } } }
    if (u > 3.8) { const out = [0, 2, 3, 5, 6, 7, 9]; for (let i = 0; i < 10; i++) { const x = 30 + i * 26, y = 432, gone = out.includes(i) && u > 4.4 + out.indexOf(i) * 0.22, col = gone ? RAMPS.metal[1] : RAMPS.gold[3];
      rect(ctx, x - 1, y - 1, 14, 32, C.ink); disc(ctx, x + 6, y + 5, 5, col); rect(ctx, x + 1, y + 12, 10, 18, col); if (gone) { lineTo(ctx, x - 2, y, x + 14, y + 30, RAMPS.red[2]); lineTo(ctx, x + 14, y, x - 2, y + 30, RAMPS.red[2]); } } }
  }
  if (S === 'virus' && u > 6.6 && u < 7.8) { const n = P(mech, 'nuc'), a = (u - 6.6) / 1.2; for (let k = 0; k < 2; k++) { const r = Math.round(10 + a * 70 - k * 14); if (r > 3) for (let q = 0; q < 6.28; q += 0.5 / r) { const x = Math.round(n.x + Math.cos(q) * r), y = Math.round(n.y + Math.sin(q) * r); if (bayer(x, y) < 1 - a) rect(ctx, x, y, 2, 2, RAMPS.gold[3]); } } }
  if (S === 'eyeA') {   // photons: in through the lens, onto the sensors; with the mirror they bounce back for a second pass
    const E = EYE_C, path = [[5, 0.45, 0.3], [1.5, 0.2, 0.2], [-1.75, -0.05, 0]], back = [[-1.75, -0.05, 0], [1.4, -0.35, 0.25]];
    const pp = path.map(([x, y, z]) => mech.projectPoint(E.x + x, E.y + y, E.z + z)), bp = back.map(([x, y, z]) => mech.projectPoint(E.x + x, E.y + y, E.z + z));
    for (let k = 0; k < 7; k++) { const a = ((u * 0.9 + k / 7) % 1), seg = a < 0.5 ? 0 : 1, f = (a - seg * 0.5) * 2, A = pp[seg], Bq = pp[seg + 1]; disc(ctx, Math.round(A.x + (Bq.x - A.x) * f), Math.round(A.y + (Bq.y - A.y) * f), 2, RAMPS.gold[3]); }
    if (u > 2.0) for (let k = 0; k < 5; k++) { const a = ((u * 0.9 + k / 5 + 0.5) % 1); disc(ctx, Math.round(bp[0].x + (bp[1].x - bp[0].x) * a), Math.round(bp[0].y + (bp[1].y - bp[0].y) * a), 2, RAMPS.teal[4]); }
  }
  if (S === 'eyeB' && u > 0.6 && u < 1.4) { const h = P(mech, 'handR'), e = P(mech, 'eyeR'), a = ((u - 0.6) * 2.5) % 1; disc(ctx, Math.round(h.x + (e.x - h.x) * a), Math.round(h.y + (e.y - h.y) * a), 2, RAMPS.teal[4]); }
  if (S === 'muscle' && u > 3.3 && u < 4.6) { const h = P(mech, 'head'), a = (u - 3.3) / 1.3; for (let k = 0; k < 10; k++) { const q = k / 10 * 6.28, r0 = 40 + a * 50; lineTo(ctx, Math.round(h.x + Math.cos(q) * r0), Math.round(h.y + 40 + Math.sin(q) * r0), Math.round(h.x + Math.cos(q) * (r0 + 14)), Math.round(h.y + 40 + Math.sin(q) * (r0 + 14)), RAMPS.gold[3]); } }
  if (S === 'heart') {   // ECG strip with the beats per minute
    const bpm = mech.bpm || 60, x0 = 16, y0 = 360, w = 286, h = 64; rect(ctx, x0 - 2, y0 - 2, w + 4, h + 4, RAMPS.green[1]); rect(ctx, x0, y0, w, h, C.ink);
    for (let x = 0; x < w; x += 12) for (let y = 0; y < h; y += 12) rect(ctx, x0 + x, y0 + y, 1, 1, RAMPS.green[0]);
    let py = y0 + 40; for (let x = 0; x < w; x++) { const tt = t - (w - x) / 120, ph = ((tt * bpm / 60) % 1), y = y0 + 40 - (ph < 0.03 ? ph / 0.03 * 30 : ph < 0.06 ? 30 - (ph - 0.03) / 0.03 * 42 : ph < 0.09 ? -12 + (ph - 0.06) / 0.03 * 12 : 0);
      lineTo(ctx, x0 + x - 1, py, x0 + x, Math.round(y), RAMPS.green[2]); py = Math.round(y); }
    outlined(ctx, bpm + ' BPM', x0, y0 + h + 10, RAMPS.green[2], 3);
    const lab = u < 2 ? 'NORMAL: 60-100' : u < 4 ? 'ATLETAS: ~40' : 'RECORDE: 27 (2005)'; outlined(ctx, lab, x0, y0 + h + 40, C.white, 2);
  }
  if (S === 'reflex') {
    if (u > 1.0 && u < 1.25) { outlined(ctx, 'PÁ!', 30, 250, C.white, 4); }
    if (u > 1.0) { const r = Math.min(u - 1.0, 0.15), s = r.toFixed(3).replace('.', ','); outlined(ctx, 'REAÇÃO: ' + s + ' S', 16, 430, u - 1.0 >= 0.15 ? RAMPS.gold[3] : C.white, 2); outlined(ctx, 'MÍNIMO HUMANO: 0,100 S', 16, 456, RAMPS.red[3], 2); }
  }
}

// ---------- the Watt card (2D) ----------
export function worldMode(t) { return sceneAt(t) === 'watt' ? '2d' : '3d'; }
export function drawWorld2D(ctx, t) {
  const u = t - B.watt[0];
  rect(ctx, 0, 0, 360, 640, C.ink); for (let y = 0; y < 640; y++) for (let x = (y & 1); x < 360; x += 2) if (bayer(x, y) < y / 640 * 0.3) rect(ctx, x, y, 1, 1, RAMPS.red[0]);
  const x = 128, y = 150, squint = u > 1.4;
  rect(ctx, x - 2, y - 2, 108, 124, C.ink); rect(ctx, x, y, 104, 120, RAMPS.bone[2]); rect(ctx, x, y + 108, 104, 12, RAMPS.bone[1]); rect(ctx, x + 4, y + 4, 96, 4, RAMPS.bone[3]);
  rect(ctx, x + 16, y + 120, 18, 8, C.ink); rect(ctx, x + 70, y + 120, 18, 8, C.ink);
  for (const ex of [x + 30, x + 74]) { if (squint) { rect(ctx, ex - 10, y + 26, 20, 4, C.ink); rect(ctx, ex - 8, y + 20, 16, 2, C.ink); } else { disc(ctx, ex, y + 26, 10, C.white); rect(ctx, ex, y + 24, 4, 4, C.ink); } }
  const dx = x + 52, dy = y + 96; rect(ctx, dx - 36, dy - 36, 72, 38, C.ink);
  for (let a = 0; a <= 1; a += 0.01) { const ang = Math.PI * (1 - a), col = a < 0.45 ? RAMPS.green[1] : a < 0.75 ? RAMPS.gold[2] : RAMPS.red[2]; for (let rr = 26; rr < 32; rr++) rect(ctx, dx + Math.cos(ang) * rr, dy - Math.sin(ang) * rr, 1, 1, col); }
  const lvl = u < 0.8 ? 0.1 : u < 1.6 ? 0.1 + 0.85 * sm((u - 0.8) / 0.6) + 0.03 * Math.sin(t * 50) : 0.05 + 0.9 * (1 - sm((u - 1.6) / 0.3)) * 0 + 0.05;
  const ang = Math.PI * (1 - lvl); lineTo(ctx, dx, dy, Math.round(dx + Math.cos(ang) * 24), Math.round(dy - Math.sin(ang) * 24), RAMPS.red[3]); lineTo(ctx, dx + 1, dy, Math.round(dx + 1 + Math.cos(ang) * 24), Math.round(dy - Math.sin(ang) * 24), RAMPS.red[3]); rect(ctx, dx - 2, dy - 2, 5, 5, RAMPS.metal[2]);
  if (u > 1.7) { const s1 = 'BRUXO COMPLETO:', s2 = 'IMPOSSÍVEL', p = u - 1.7 < 0.08 ? 1 : 0, w = textWidth(s2, 3 + p), bx = 153 - w / 2, by = 330;
    center(ctx, s1, by - 26, C.white, 2); rect(ctx, bx - 8, by - 6, w + 16, 34 + p * 6, RAMPS.red[2]); rect(ctx, bx - 5, by - 3, w + 10, 28 + p * 6, C.ink); text(ctx, s2, bx, by + 2, RAMPS.red[3], 3 + p); }
  if (u > 2.6) { center(ctx, 'OS PEDAÇOS: JÁ EXISTEM,', 390, C.white, 2); center(ctx, 'MAS SÓ PRA', 414, RAMPS.teal[3], 3); center(ctx, 'TRATAR DOENÇA', 442, RAMPS.teal[3], 3); }
}

// ---------- titles, tags, pill ----------
function titles(ctx, t, T) {
  const cols = { white: C.white, gold: RAMPS.gold[3], red: RAMPS.red[3], cream: C.cream, teal: RAMPS.teal[3] };
  for (const TI of T.TITLES) { if (t < TI.t0 || t >= TI.t1) continue; let y = TI.y;
    for (const [str, sc0, col, at] of TI.lines) { const t0 = at ?? TI.t0, h = 7 * sc0 + 8;
      if (t >= t0) { const pop = t - t0 < 0.07 ? 1 : 0, sc = sc0 + pop, w = textWidth(str, sc); let x = Math.max(8, Math.min(302 - w, 153 - Math.round(w / 2))), yy = y - pop * 3;
        for (let dx = -2; dx <= 2; dx++) for (let dy = -2; dy <= 2; dy++) if (dx || dy) text(ctx, str, x + dx, yy + dy, C.ink, sc);
        text(ctx, str, x, yy, cols[col], sc); }
      y += h; } }
}
function tag(ctx, tg, t, p) {
  const age = t - tg.t0, left = tg.t1 - t, sc = 2, w = textWidth(tg.text, sc), bw = w + 10, bh = 22, [bx, by] = tg.box;
  if (left < 0.12 && bayer(bx, by) > left / 0.12) return;
  const u = cl(age / 0.16);
  if (p) { const ex = p[0] < bx ? bx : p[0] > bx + bw ? bx + bw : Math.round(p[0]), ey = p[1] < by ? by : by + bh;
    rect(ctx, p[0] - 2, p[1] - 2, 5, 5, C.ink); rect(ctx, p[0] - 1, p[1] - 1, 3, 3, C.white);
    lineTo(ctx, p[0] + 1, p[1] + 1, ex + 1, ey + 1, C.ink, u); lineTo(ctx, p[0], p[1], ex, ey, C.white, u); }
  if (u < 1) return;
  rect(ctx, bx - 1, by - 1, bw + 2, bh + 2, C.cream); rect(ctx, bx, by, bw, bh, C.ink);
  text(ctx, tg.text.slice(0, Math.ceil(tg.text.length * cl((age - 0.16) / 0.22))), bx + 5, by + 4, C.white, sc);
}
function icon(ctx, kind, x, y, col) { const tri = (x0, dir) => { for (let i = 0; i < 6; i++) rect(ctx, dir > 0 ? x0 + i : x0 + 5 - i, y + i, 1, 13 - i * 2, col); };
  if (kind === 'play') tri(x, 1); if (kind === 'rw') { tri(x, -1); tri(x + 6, -1); } }
function pill(ctx, Pq, t) { const x = 12, y = 494, col = Pq.icon === 'rw' && Math.floor(t * 4) % 2 ? C.cream : C.white;
  for (const [dx, dy] of [[-1, 0], [1, 0], [0, -1], [0, 1]]) icon(ctx, Pq.icon, x + dx, y + dy, C.ink); icon(ctx, Pq.icon, x, y, col); outlined(ctx, Pq.text, x + (Pq.icon === 'play' ? 14 : 20), y, col, 2); }
function vhs(ctx, t) {
  const src = ctx.getImageData(0, 0, 360, 640), s = new Uint32Array(src.data.buffer), d = new Uint32Array(s.length);
  for (let y = 0; y < 640; y++) { const off = Math.round(Math.sin(y * 0.05 + t * 40) * 3 + (Math.sin(y * 0.9 + t * 70) > 0.96 ? 14 : 0)); for (let x = 0; x < 360; x++) d[y * 360 + x] = s[y * 360 + Math.min(359, Math.max(0, x + off))]; }
  src.data.set(new Uint8ClampedArray(d.buffer)); ctx.putImageData(src, 0, 0);
  for (let y = Math.floor(t * 300) % 640, i = 0; i < 3; i++, y = (y + 211) % 640) rect(ctx, 0, y, 360, 1, C.cream);
}
export function drawReel(ctx, t, mech, T) {
  if (t >= B.ask[0] && t < B.ask[0] + 0.45) vhs(ctx, t);
  for (const tg of T.TAGS) { if (t < tg.t0 || t >= tg.t1) continue; const q = mech.project(tg.at); tag(ctx, tg, t, q.z <= 1 && q.x > -20 && q.x < 380 && q.y > -20 && q.y < 660 ? [q.x, q.y] : null); }
  for (const Pq of T.PILLS) if (t >= Pq.t0 && t < Pq.t1) pill(ctx, Pq, t);
  titles(ctx, t, T);
}
