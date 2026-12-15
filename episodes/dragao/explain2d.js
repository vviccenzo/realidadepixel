// 2D explanation cards (pixel art, drawn at 360x640): the energy ladder, the everyday bill, Watt's verdict.
import { C, RAMPS, bayer } from '../../common/palette.js';
import { rect, text } from '../../common/hud.js';
import { textWidth } from '../../common/font.js';
import { B } from './timeline.js';

const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const sm = u => { u = cl(u); return u * u * (3 - 2 * u); };
const disc = (ctx, x, y, r, col, dith = 1) => { for (let yy = -r; yy <= r; yy++) for (let xx = -r; xx <= r; xx++) if (xx * xx + yy * yy <= r * r + r * 0.6 && (dith >= 1 || bayer(x + xx, y + yy) < dith)) rect(ctx, x + xx, y + yy, 1, 1, col); };
const ring = (ctx, x, y, r, w, col) => { for (let yy = -r; yy <= r; yy++) for (let xx = -r; xx <= r; xx++) { const d = Math.sqrt(xx * xx + yy * yy); if (d <= r + 0.3 && d > r - w) rect(ctx, x + xx, y + yy, 1, 1, col); } };
function line(ctx, x0, y0, x1, y1, col, w = 1) { const n = Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0), 1); for (let i = 0; i <= n; i++) rect(ctx, Math.round(x0 + (x1 - x0) * i / n), Math.round(y0 + (y1 - y0) * i / n), w, w, col); }
function out(ctx, s, x, y, col, sc) { for (const [dx, dy] of [[-1, 0], [1, 0], [0, -1], [0, 1], [-1, -1], [1, 1], [-1, 1], [1, -1]]) text(ctx, s, x + dx, y + dy, C.ink, sc); text(ctx, s, x, y, col, sc); }
const cx = (s, sc) => 157 - Math.round(textWidth(s, sc) / 2);   // centred in the safe width (x 8..306)
function pop(t, t0) { return t < t0 ? -1 : t - t0 < 0.07 ? 1 : 0; }

function background(ctx, t, tint) {
  rect(ctx, 0, 0, 360, 640, C.bg);
  for (let y = 0; y < 640; y += 2) { const k = y / 640; for (let x = (y / 2) % 2; x < 360; x += 2) if (bayer(x, y) < 0.35 * k) rect(ctx, x, y, 1, 1, tint); }
  for (let i = 0; i < 40; i++) { const x = (i * 97 + Math.floor(t * 6) * (i % 3)) % 360, y = (i * 211) % 640; rect(ctx, x, y, 1, 1, i % 5 ? C.pDim : C.p); }
}
function header(ctx, s, t, t0, col = C.cream) { if (t < t0) return; const w = textWidth(s, 2); rect(ctx, cx(s, 2) - 6, 92, w + 12, 24, C.ink); rect(ctx, cx(s, 2) - 6, 114, w + 12, 2, col); text(ctx, s, cx(s, 2), 97, col, 2); }

// ---------- icons (procedural pixel art, ~28 px) ----------
function iconHero(ctx, x, y) {
  disc(ctx, x, y + 2, 11, RAMPS.skin[3]); disc(ctx, x - 1, y + 4, 9, RAMPS.skin[3]);
  for (let i = -12; i <= 12; i++) rect(ctx, x + i, y - 9 + Math.abs(i) / 3, 1, 6 - Math.abs(i) / 5, RAMPS.hair[3]);
  rect(ctx, x - 6, y + 1, 4, 5, C.white); rect(ctx, x + 3, y + 1, 4, 5, C.white); rect(ctx, x - 5, y + 2, 2, 3, RAMPS.teal[2]); rect(ctx, x + 4, y + 2, 2, 3, RAMPS.teal[2]);
  rect(ctx, x - 2, y + 9, 5, 1, RAMPS.red[2]);
}
function iconMushroom(ctx, x, y, big) {
  const k = big ? 1.35 : 1;
  rect(ctx, x - 3 * k, y - 2, 6 * k, 16, RAMPS.gold[1]); rect(ctx, x - 2 * k, y - 2, 2, 16, RAMPS.gold[2]);
  disc(ctx, x, y - 8, Math.round(9 * k), RAMPS.red[2]); disc(ctx, x - 4, y - 10, Math.round(6 * k), RAMPS.gold[2]); disc(ctx, x + 4, y - 7, Math.round(5 * k), RAMPS.red[3]);
  rect(ctx, x - 12 * k, y + 13, 24 * k, 3, RAMPS.gold[1]);
  if (big) ring(ctx, x, y - 1, 15, 1, RAMPS.bone[2]);
}
function iconGlobe(ctx, x, y, t) {
  disc(ctx, x, y, 12, RAMPS.blue[2]);
  for (let yy = -12; yy <= 12; yy++) for (let xx = -12; xx <= 12; xx++) if (xx * xx + yy * yy <= 140) { const u = Math.sin((xx + t * 6) * 0.35) + Math.cos(yy * 0.45 + xx * 0.1); if (u > 0.8) rect(ctx, x + xx, y + yy, 1, 1, RAMPS.green[1]); }
  for (let i = 0; i < 6; i++) rect(ctx, x - 8 + ((i * 7 + Math.floor(t * 4)) % 16), y - 6 + (i * 5) % 12, 1, 1, RAMPS.gold[3]);
  ring(ctx, x, y, 12, 1, C.ink);
}
function iconDragon(ctx, x, y) {
  for (let i = 0; i < 18; i++) rect(ctx, x - 12 + i, y - 4 + Math.round(i * 0.25), 3, 12 - Math.round(i * 0.45), RAMPS.skin[1]);
  for (let i = 0; i < 10; i++) rect(ctx, x - 10 + i, y - 4 - Math.round(i * 0.9), 2, 2, RAMPS.bone[2]);
  rect(ctx, x - 4, y - 1, 4, 3, RAMPS.gold[3]); rect(ctx, x - 3, y - 1, 1, 3, C.ink);
  for (let i = 0; i < 4; i++) rect(ctx, x + 1 + i * 3, y + 6, 1, 3, C.white);
  rect(ctx, x - 12, y + 2, 4, 4, RAMPS.gold[1]);
}
function iconShower(ctx, x, y, t) {
  rect(ctx, x - 40, y - 40, 50, 6, RAMPS.metal[2]); rect(ctx, x + 4, y - 40, 6, 24, RAMPS.metal[2]); rect(ctx, x - 40, y - 40, 50, 2, RAMPS.metal[3]);
  rect(ctx, x - 14, y - 18, 40, 10, RAMPS.metal[3]); rect(ctx, x - 14, y - 10, 40, 3, RAMPS.metal[1]);
  for (let i = 0; i < 7; i++) rect(ctx, x - 11 + i * 6, y - 7, 2, 2, C.ink);
  rect(ctx, x - 52, y - 54, 16, 22, RAMPS.lav[1]); rect(ctx, x - 50, y - 50, 12, 4, RAMPS.gold[3]); text(ctx, 'W', x - 47, y - 44, C.ink, 1);   // the heater box
  for (let i = 0; i < 26; i++) { const sx = x - 11 + (i % 7) * 6 + (i % 2), sy = y - 4 + ((i * 23 + t * 160) % 90); rect(ctx, sx, sy, 1, 3, RAMPS.teal[3]); }
}
function iconGalaxy(ctx, x, y, t) {
  for (let a = 0; a < 18; a += 0.12) { const r = a * 0.9, px = x + Math.cos(a * 0.7 + t) * r, py = y + Math.sin(a * 0.7 + t) * r * 0.5; rect(ctx, Math.round(px), Math.round(py), 1, 1, a < 6 ? RAMPS.gold[4] : RAMPS.lav[2]);
    rect(ctx, Math.round(2 * x - px), Math.round(2 * y - py), 1, 1, a < 6 ? RAMPS.gold[3] : RAMPS.lav[1]); }
}
function xMark(ctx, x, y) { for (let i = 0; i < 9; i++) { rect(ctx, x + i, y + i, 2, 2, RAMPS.red[2]); rect(ctx, x + 8 - i, y + i, 2, 2, RAMPS.red[2]); } }

// ---------- the energy ladder ----------
const STEPS = [
  ['VOCÊ: 1 DIA DE COMIDA', '8 MJ', iconHero, ''],
  ['BOMBA DE HIROSHIMA', '63 TJ', (c, x, y) => iconMushroom(c, x, y, false), 'X8 MILHÕES'],
  ['TSAR BOMBA', '210 PJ', (c, x, y) => iconMushroom(c, x, y, true), 'X3.300'],
  ['HUMANIDADE EM 1 ANO', '6 X 10²⁰ J', iconGlobe, 'X2.900'],
  ['CRIAR O DRAGÃO', '9 X 10²³ J', iconDragon, 'X1.450'],
];
function escada(ctx, t) {
  const t0 = B.ex.escada[0];
  background(ctx, t, RAMPS.gold[0]);
  header(ctx, 'A ESCADA DA ENERGIA', t, t0 + 0.05);
  const rowY = k => 486 - 80 * k, at = k => t0 + 0.4 + k * 0.85, railX = 34;
  // the rail (a ladder going up)
  const top = rowY(Math.min(4, Math.max(0, Math.floor((t - t0 - 0.4) / 0.85))));
  for (let y = top; y <= rowY(0); y++) { rect(ctx, railX - 15, y, 2, 1, RAMPS.lav[0]); rect(ctx, railX + 14, y, 2, 1, RAMPS.lav[0]); if ((y - top) % 8 === 0) rect(ctx, railX - 15, y, 31, 1, RAMPS.lav[0]); }
  STEPS.forEach(([name, val, ico, mult], k) => {
    const p = pop(t, at(k)); if (p < 0) return;
    const y = rowY(k), last = k === 4, shake = last && t > at(k) ? Math.round(Math.sin(t * 90) * 2 * Math.max(0, 1 - (t - at(k)) / 0.5)) : 0;
    rect(ctx, railX - 18, y - 18, 36, 36, C.ink); rect(ctx, railX - 18, y + 17, 36, 2, last ? RAMPS.red[2] : RAMPS.gold[1]);
    ico(ctx, railX + shake, y, t);
    out(ctx, name, 62 + shake, y - 14, C.white, 2);
    out(ctx, val, 62 + shake, y + 2, last ? RAMPS.red[3] : RAMPS.gold[3], p > 0 ? 3 : 2 + (last ? 1 : 0));
    if (mult) { const my = y + 40, w = textWidth(mult, 1); rect(ctx, 200, my - 2, w + 6, 11, C.ink); text(ctx, mult, 203, my, RAMPS.red[3], 1); line(ctx, 194, my + 4, 199, my + 4, RAMPS.red[3]); }
  });
  // the hero climbs the rail, step by step
  const k = Math.min(4, Math.max(0, (t - t0 - 0.4) / 0.85)), kf = Math.floor(k), fr = sm((k - kf) / 0.35);
  if (t > t0 + 0.4 && kf < 4) { const y = rowY(kf) + (rowY(kf + 1) - rowY(kf)) * fr - Math.sin(fr * Math.PI) * 14; rect(ctx, railX + 22, Math.round(y) - 6, 5, 5, RAMPS.skin[3]); rect(ctx, railX + 22, Math.round(y) - 7, 5, 2, RAMPS.hair[3]); rect(ctx, railX + 22, Math.round(y) - 1, 5, 6, RAMPS.blue[3]); }
  if (t > B.ex.escada[0] + 4.7) { const s = '1.450 ANOS DA HUMANIDADE'; rect(ctx, cx(s, 2) - 4, 128, textWidth(s, 2) + 8, 20, RAMPS.red[1]); text(ctx, s, cx(s, 2), 132, C.white, 2); }
}

// ---------- the everyday bill ----------
function fmtInt(n) { return Math.floor(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g, '.'); }
function conta(ctx, t) {
  const t0 = B.ex.conta[0];
  background(ctx, t, RAMPS.teal[0]);
  header(ctx, 'NA CONTA DE LUZ', t, t0 + 0.05, RAMPS.teal[4]);
  iconShower(ctx, 168, 210, t);
  if (t > t0 + 0.3) out(ctx, 'UM CHUVEIRO DE 5.500 W', cx('UM CHUVEIRO DE 5.500 W', 2), 300, C.white, 2);
  if (t > t0 + 0.6) out(ctx, 'LIGADO POR:', cx('LIGADO POR:', 2), 324, C.cream, 2);
  const u = cl((t - (t0 + 0.8)) / 1.3), yrs = Math.pow(10, 12.71 * sm(u));
  if (t > t0 + 0.8) { const s = u < 1 ? fmtInt(yrs) + ' ANOS' : '5 TRILHÕES', sc = u < 1 ? 2 : 4; out(ctx, s, cx(s, sc), 352, RAMPS.gold[3], sc); if (u >= 1) out(ctx, 'DE ANOS', cx('DE ANOS', 3), 388, RAMPS.gold[3], 3); }
  if (t > t0 + 2.8) { iconGalaxy(ctx, 157, 440, t); const s = '376X A IDADE DO UNIVERSO'; rect(ctx, cx(s, 2) - 4, 460, textWidth(s, 2) + 8, 20, RAMPS.red[1]); text(ctx, s, cx(s, 2), 464, C.white, 2); }
}

// ---------- Watt, the meter mascot, gives the verdict ----------
function watt(ctx, t) {
  const t0 = B.ex.veredito[0], X = 157, Y = 250;
  background(ctx, t, RAMPS.red[0]);
  header(ctx, 'VEREDITO DO WATT', t, t0 + 0.05, RAMPS.gold[3]);
  const rise = sm((t - (t0 + 0.4)) / 1.2), popT = t0 + 1.6, popped = t >= popT, shake = !popped && rise > 0.6 ? Math.round(Math.sin(t * 80) * 2 * (rise - 0.6) * 2.5) : 0;
  const bx = X - 56 + shake, by = Y - 70;
  // body: rounded cream box with a dark outline, little feet
  rect(ctx, bx - 2, by + 2, 116, 132, C.ink); rect(ctx, bx, by, 112, 130, RAMPS.bone[2]); rect(ctx, bx + 4, by + 4, 104, 4, RAMPS.bone[3]); rect(ctx, bx, by + 120, 112, 10, RAMPS.bone[1]);
  rect(ctx, bx + 18, by + 130, 18, 8, C.ink); rect(ctx, bx + 76, by + 130, 18, 8, C.ink);
  // eyes: follow the needle, go wide, then X X when it pops
  for (const ex of [bx + 34, bx + 78]) {
    if (popped) { for (let i = 0; i < 11; i++) { rect(ctx, ex - 5 + i, by + 22 + i, 2, 2, C.ink); rect(ctx, ex + 5 - i, by + 22 + i, 2, 2, C.ink); } continue; }
    const r = 10 + Math.round(rise * 3); disc(ctx, ex, by + 28, r, C.white); ring(ctx, ex, by + 28, r, 1, C.ink);
    disc(ctx, ex - 3 + Math.round(rise * 6), by + 28 - Math.round(rise * 3), 4, C.ink);
  }
  if (rise > 0.5 && !popped) { disc(ctx, bx + 104, by + 14 + Math.round((t * 40) % 10), 3, RAMPS.teal[3]); }   // sweat
  // dial: a half circle, green -> gold -> red, the needle
  const dx = bx + 56, dy = by + 104;
  rect(ctx, dx - 44, dy - 44, 88, 46, C.ink);
  for (let a = 0; a <= 1; a += 0.01) { const ang = Math.PI * (1 - a), col = a < 0.45 ? RAMPS.green[1] : a < 0.75 ? RAMPS.gold[2] : RAMPS.red[2]; for (let r = 34; r < 40; r++) rect(ctx, Math.round(dx + Math.cos(ang) * r), Math.round(dy - Math.sin(ang) * r), 1, 1, col); }
  text(ctx, 'W', dx - 3, dy - 16, RAMPS.lav[1], 1);
  if (!popped) { const ang = Math.PI * (1 - rise * 1.02); line(ctx, dx, dy, Math.round(dx + Math.cos(ang) * 32), Math.round(dy - Math.sin(ang) * 32), RAMPS.red[3], 2); }
  else { const a = t - popT, px = dx + 30 + a * 160, py = dy - 30 - a * 220 + a * a * 600; line(ctx, Math.round(px), Math.round(py), Math.round(px + Math.cos(a * 20) * 18), Math.round(py + Math.sin(a * 20) * 18), RAMPS.red[3], 2);
    for (let i = 0; i < 5; i++) line(ctx, dx - 20 + i * 9, dy - 40 + (i % 2) * 6, dx - 14 + i * 9, dy - 26, C.white);   // cracked glass
    if (a < 0.3) for (let i = 0; i < 12; i++) { const ang = i / 12 * Math.PI * 2; rect(ctx, Math.round(dx + 30 + Math.cos(ang) * a * 120), Math.round(dy - 30 + Math.sin(ang) * a * 120), 2, 2, RAMPS.gold[3]); } }
  rect(ctx, dx - 2, dy - 2, 5, 5, C.ink);
  // the stamp + the three reasons
  if (t >= t0 + 2.1) { const s = 'IMPOSSÍVEL', p = t - (t0 + 2.1) < 0.08 ? 1 : 0, sc = 4 + p, w = textWidth(s, sc), x = cx(s, sc), y = 352 - p * 3;
    rect(ctx, x - 9, y - 9, w + 18, 7 * sc + 18, RAMPS.red[2]); rect(ctx, x - 6, y - 6, w + 12, 7 * sc + 12, C.bg); rect(ctx, x - 4, y - 4, w + 8, 7 * sc + 8, RAMPS.red[2]); rect(ctx, x - 2, y - 2, w + 4, 7 * sc + 4, C.bg); text(ctx, s, x, y, RAMPS.red[3], sc); }
  [['ENERGIA: 1.450 ANOS', 0], ['OSSOS: QUEBRAM', 1], ['VOO: NÃO DECOLA', 2]].forEach(([s, i]) => { if (t < t0 + 2.7 + i * 0.4) return; const y = 410 + i * 26; xMark(ctx, 40, y); out(ctx, s, 58, y, C.white, 2); });
}

export function render2D(ctx, t) {
  const X = B.ex;
  if (t < X.conta[0]) escada(ctx, t); else if (t < X.veredito[0]) conta(ctx, t); else watt(ctx, t);
}
