// Reel cut FX: 3D-phase effects, the 2D cross-section switch, tiny labels, VCR pill, transitions, the one number, end card.
import { C, RAMPS, bayer } from '../../common/palette.js';
import { rect, text } from '../../common/hud.js';
import { textWidth } from '../../common/font.js';
import { B } from './timeline.js';
import { render2D, tempAt } from './xsection.js';

const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const in2D = t => t >= B.x2d[0] && t < B.out[1];
const inCard = t => t >= B.end[0];

// ---------- 3D phase ----------
const disc = (ctx, x, y, r, col, dith = 1) => { for (let yy = -r; yy <= r; yy++) for (let xx = -r; xx <= r; xx++) if (xx * xx + yy * yy <= r * r && (dith >= 1 || bayer(x + xx, y + yy) < dith)) rect(ctx, x + xx, y + yy, 1, 1, col); };
function rngf(seed) { let s = seed >>> 0; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); }
export function drawFX(ctx, t, mech) {
  if (in2D(t) || inCard(t)) return;
  const palm = mech.project('palmR'), bo = mech.project('boulder');
  // charge: a dithered glow gathers at the open palm
  if (t >= B.aim[0] + 0.4 && t < B.fire[0] + 0.1 && palm.z <= 1) { const k = cl((t - B.aim[0] - 0.4) / 0.6); disc(ctx, palm.x, palm.y, Math.round(3 + 9 * k + Math.sin(t * 40) * 1.5), RAMPS.lav[2], 0.55 * k); disc(ctx, palm.x, palm.y, Math.round(2 + 4 * k), RAMPS.bone[3], 0.9 * k); }
  // beam: palm -> boulder, white core, gold body, flickering ragged edge
  if (t >= B.fire[0] && t < B.fire[1] && palm.z <= 1) {
    const u = cl((t - B.fire[0]) / 0.12), ex = palm.x + (bo.x - palm.x) * u, ey = palm.y + (bo.y - palm.y) * u;
    const len = Math.hypot(ex - palm.x, ey - palm.y) || 1, nx = -(ey - palm.y) / len, ny = (ex - palm.x) / len, fade = cl((B.fire[1] - t) / 0.2);
    for (let i = 0; i <= len; i++) {
      const x = palm.x + (ex - palm.x) * i / len, y = palm.y + (ey - palm.y) * i / len, wv = (9 + 3 * Math.sin(i * 0.3 - t * 60) + 2 * Math.sin(i * 0.11 + t * 23)) * fade * (0.45 + 0.55 * i / len);
      for (let j = -wv - 3; j <= wv + 3; j++) { const a = Math.abs(j), col = a < wv * 0.4 ? RAMPS.bone[3] : a < wv * 0.75 ? RAMPS.lav[2] : a < wv ? RAMPS.lav[1] : RAMPS.lav[0]; if (a > wv && bayer(Math.round(x + nx * j), Math.round(y + ny * j)) > 0.35) continue; rect(ctx, Math.round(x + nx * j), Math.round(y + ny * j), 1, 1, col); }
    }
    disc(ctx, palm.x, palm.y, Math.round(10 * fade), RAMPS.bone[3], 0.8);
    if (u >= 1) { disc(ctx, bo.x, bo.y, Math.round(20 + 5 * Math.sin(t * 50)), RAMPS.lav[2], 0.6); disc(ctx, bo.x, bo.y, Math.round(11 + 3 * Math.sin(t * 50)), RAMPS.bone[3], 0.9); }
  }
  // boom: flash, debris, dust
  if (t >= B.boom && t < B.hook[0] + 0.3) {
    const a = t - B.boom, r = rngf(9);
    if (a < 0.07) rect(ctx, 0, 0, 360, 640, RAMPS.bone[3]);
    disc(ctx, bo.x, bo.y, Math.round(10 + a * 160), RAMPS.gold[4], cl(0.8 - a * 2));
    for (let i = 0; i < 60; i++) { const ang = r() * Math.PI * 2, sp = 80 + r() * 260, x = bo.x + Math.cos(ang) * sp * a, y = bo.y + Math.sin(ang) * sp * a * 0.7 + 300 * a * a; disc(ctx, Math.round(x), Math.round(y), 1 + Math.round(r() * 2), i % 3 ? RAMPS.metal[2] : RAMPS.metal[3]); }
    for (let i = 0; i < 14; i++) { const ang = r() * Math.PI * 2, d = 10 + a * (60 + r() * 50); disc(ctx, Math.round(bo.x + Math.cos(ang) * d), Math.round(bo.y + 10 + Math.sin(ang) * d * 0.4), Math.round(6 + a * 24), RAMPS.gold[1], 0.45 * cl(1 - a)); }
  }
  // 1 s later: the body overheats (74 °C) and steams
  if (t >= B.hook[0] && t < B.rewind[0] + 0.6) {
    const k = cl((t - B.hook[0]) / 0.6) * (t > B.rewind[0] ? cl(1 - (t - B.rewind[0]) / 0.6) : 1), c = mech.project('chestH');
    for (let y = -110; y <= 130; y++) for (let x = -46; x <= 46; x++) { const d = x * x / 2116 + (y - 10) * (y - 10) / 14400; if (d < 1 && bayer(c.x + x, c.y + y) < k * 0.7 * (1 - d)) rect(ctx, c.x + x, c.y + y, 1, 1, (y + x) % 3 ? RAMPS.red[3] : RAMPS.gold[4]); }
    steam(ctx, mech.project('headTop'), t, k, RAMPS.bone[3], 80);
    steam(ctx, palm, t + 0.3, k, RAMPS.bone[3], 50);
  }
  // after: a tiny puff from the palm, nothing else
  if (t >= 30.75 && t < 31.6 && palm.z <= 1) { const a = t - 30.75; for (let i = 0; i < 5; i++) disc(ctx, Math.round(palm.x + 6 + a * 40 + i * 3), Math.round(palm.y - a * 10 + Math.sin(i) * 3), 2 + Math.round(a * 4), RAMPS.bone[2], 0.4 * (1 - a / 0.85)); }
}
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
// tiny label: thin leader from the point, then the word(s)
function tag(ctx, tg, t, p) {
  if (!p) return;
  const age = t - tg.t0, left = tg.t1 - t, u = cl(age / 0.18), sc = 2;
  const sx = tg.side[1] === 'r' ? 1 : -1, sy = tg.side[0] === 'u' ? -1 : 1;
  const ex = p[0] + sx * 22, ey = p[1] + sy * 22, w = textWidth(tg.text, sc);
  if (left < 0.12 && bayer(p[0], p[1]) > left / 0.12) return;
  rect(ctx, p[0] - 1, p[1] - 1, 3, 3, C.ink); rect(ctx, p[0], p[1], 1, 1, C.white);
  lineTo(ctx, p[0], p[1], ex, ey, C.white, u);
  if (u < 1) return;
  const tx = Math.max(6, Math.min(354 - w, sx > 0 ? ex + 2 : ex - w - 2)), ty = ey - (sy < 0 ? 16 : 0);
  lineTo(ctx, ex, ey, sx > 0 ? ex + Math.min(w, 8) : ex - Math.min(w, 8), ey, C.white);
  const n = Math.ceil(tg.text.length * cl((age - 0.18) / 0.2));
  outlined(ctx, tg.text.slice(0, n), tx, ty, C.white, sc);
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
  const x = 12, y = 34, col = blink === 1 ? C.white : C.cream;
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
  const mode = worldMode(t);
  if (mode === 'card') { endCard(ctx, t, T); return; }
  // transitions
  if (mode === '3d' && t >= B.into[0] && t < B.x2d[0]) { const w = mech.project('armR'), u = (t - B.into[0]) / (B.x2d[0] - B.into[0]); pixelZoom(ctx, w.x, w.y, 1 + 9 * u * u); }
  if (mode === '2d' && t < B.x2d[0] + 0.35) { const u = (t - B.x2d[0]) / 0.35; pixelZoom(ctx, 180, 300, 1 + 4 * (1 - u) * (1 - u)); }
  if (mode === '2d' && t >= B.out[0]) { const u = (t - B.out[0]) / (B.out[1] - B.out[0]); pixelZoom(ctx, 180, 320, 1 + 4 * u * u); }
  if (mode === '3d' && t >= B.out[1] && t < B.out[1] + 0.45) { const w = mech.project('palmR'), u = (t - B.out[1]) / 0.45; pixelZoom(ctx, w.x, w.y, 1 + 3 * (1 - u) * (1 - u)); }
  if (t >= B.rewind[0] && t < B.rewind[1]) vhs(ctx, t, 1);
  if (t >= B.back[0] && t < B.back[1]) vhs(ctx, t, 0.8);
  // labels
  for (const tg of T.TAGS) {
    if (t < tg.t0 || t >= tg.t1) continue;
    let p = null;
    if (tg.at[0] === '3d' && mode === '3d') { const q = mech.project(tg.at[1]); if (q.z <= 1) p = [q.x, q.y]; }
    if (tg.at[0] === '2d' && mode === '2d' && last2D) p = typeof tg.at[1] === 'string' ? last2D.tags[tg.at[1]] : [Math.round((tg.at[1] - last2D.cam.cx) * last2D.cam.z + 180), Math.round((tg.at[2] - last2D.cam.cy) * last2D.cam.z + 320)];
    tag(ctx, tg, t, p);
  }
  for (const P of T.PILLS) if (t >= P.t0 && t < P.t1) pill(ctx, P, t);
  if (t >= B.freeze[0] && t < B.freeze[1]) bigNumber(ctx, t, T);
}
