// Pixel-art kit for the "ler mentes" episode: the whole frame is drawn at 180x320 and blown up 2x.
// Characters (the series' hero + pedestrians in other colours/hair), street, lab, props, icons.
import { C, RAMPS, bayer } from '../../common/palette.js';

export const LW = 180, LH = 320, FLOOR = 238;
export const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
export const sm = u => { u = cl(u); return u * u * (3 - 2 * u); };
export const R = (c, x, y, w, h, col) => { c.fillStyle = col; c.fillRect(Math.round(x), Math.round(y), Math.round(w), Math.round(h)); };
export const disc = (c, x, y, r, col, dith = 1) => { for (let yy = -r; yy <= r; yy++) for (let xx = -r; xx <= r; xx++) if (xx * xx + yy * yy <= r * r + r * 0.5 && (dith >= 1 || bayer(Math.round(x) + xx & 63, Math.round(y) + yy & 63) < dith)) R(c, x + xx, y + yy, 1, 1, col); };
export const ring = (c, x, y, rx, ry, col, step = 0.05, from = 0, to = 6.283) => { for (let a = from; a < to; a += step) R(c, x + Math.cos(a) * rx, y + Math.sin(a) * ry, 1, 1, col); };
export function line(c, x0, y0, x1, y1, col) { const n = Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0), 1); for (let i = 0; i <= n; i++) R(c, x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n, 1, 1, col); }
export function rng(seed) { let s = seed >>> 0; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); }

// ---------- people ----------
export const LOOKS = {
  hero: { skin: RAMPS.skin[3], skin2: RAMPS.skin[2], hair: RAMPS.hair[3], hair2: RAMPS.hair[2], style: 'hero', shirt: RAMPS.blue[3], shirt2: RAMPS.blue[2], pants: RAMPS.blue[0], scarf: true },
  ana: { skin: RAMPS.skin[2], skin2: RAMPS.skin[1], hair: RAMPS.hair[0], hair2: RAMPS.hair[1], style: 'long', shirt: RAMPS.teal[2], shirt2: RAMPS.teal[1], pants: RAMPS.ink[3] },
  beto: { skin: RAMPS.skin[4], skin2: RAMPS.skin[3], hair: RAMPS.red[1], hair2: RAMPS.red[0], style: 'cap', shirt: RAMPS.gold[2], shirt2: RAMPS.gold[1], pants: RAMPS.metal[1] },
  dona: { skin: RAMPS.skin[3], skin2: RAMPS.skin[2], hair: RAMPS.metal[3], hair2: RAMPS.metal[2], style: 'bun', shirt: RAMPS.red[2], shirt2: RAMPS.red[1], pants: RAMPS.lav[0] },
  cara: { skin: RAMPS.skin[1], skin2: RAMPS.skin[0], hair: RAMPS.hair[0], hair2: RAMPS.ink[2], style: 'short', shirt: RAMPS.lav[1], shirt2: RAMPS.lav[0], pants: RAMPS.ink[3] },
  paciente: { skin: RAMPS.skin[2], skin2: RAMPS.skin[1], hair: RAMPS.hair[1], hair2: RAMPS.hair[0], style: 'short', shirt: RAMPS.teal[4], shirt2: RAMPS.teal[3], pants: RAMPS.teal[3] },
  moca: { skin: RAMPS.skin[4], skin2: RAMPS.skin[3], hair: RAMPS.gold[3], hair2: RAMPS.gold[2], style: 'long', shirt: RAMPS.green[1], shirt2: RAMPS.green[0], pants: RAMPS.blue[1] },
};
export const POSE = {
  idle: (t) => ({ legF: 0.12, knF: 0, legB: -0.12, knB: 0, armF: 0.15, elF: -0.2, armB: -0.15, elB: 0.2, bob: Math.sin(t * 3) > 0.6 ? 1 : 0 }),
  walk: (ph) => { const a = Math.sin(ph); return { legF: a * 0.65, knF: Math.max(0, -a) * 0.9 + 0.15, legB: -a * 0.65, knB: Math.max(0, a) * 0.9 + 0.15, armF: -a * 0.7, elF: -0.7, armB: a * 0.7, elB: -0.7, bob: Math.abs(Math.cos(ph)) > 0.7 ? 0 : -1 }; },
  holdHead: (t) => ({ legF: 0.25, knF: 0.3, legB: -0.25, knB: 0.3, armF: 2.6, elF: 1.9, armB: -2.6, elB: -1.9, bob: Math.round(Math.sin(t * 30)), sx: 1 + 0.04 * Math.sin(t * 40) }),
  point: (t) => ({ legF: 0.12, knF: 0, legB: -0.12, knB: 0, armF: 1.55, elF: 0, armB: -0.15, elB: 0.2, bob: 0 }),
  hold: (t) => ({ legF: 0.12, knF: 0, legB: -0.12, knB: 0, armF: 1.2, elF: 0.6, armB: -0.15, elB: 0.2, bob: Math.sin(t * 3) > 0.6 ? 1 : 0 }),
  back: (ph) => { const a = Math.sin(ph); return { legF: -a * 0.5, knF: 0.3, legB: a * 0.5, knB: 0.3, armF: 0.4, elF: 0.6, armB: -0.4, elB: -0.6, bob: Math.abs(Math.cos(ph)) > 0.7 ? 0 : -1 }; },
};
let spr = null, sctx = null;
export const K = 1.5, SW = 72, SH = 84;
// look: LOOKS entry; o: { eyes: 'normal'|'dizzy'|'squint'|'closed'|'wide', mouth, antenna: 0..1 (bulb), phone, hairUp }
export function person(c, x, y, look, pose, o = {}, flip = false) {
  if (!spr) { spr = document.createElement('canvas'); spr.width = SW; spr.height = SH; sctx = spr.getContext('2d'); }
  const s = sctx; s.clearRect(0, 0, SW, SH);
  const ox = SW / 2, oy = SH - 4, sx = (pose.sx || 1) * K, sy = (pose.sy || 1) * K;
  const P = (px, py) => [ox + Math.round(px * sx), oy + Math.round(py * sy)];
  const box = (x0, y0, x1, y1, col) => { const [a, b] = P(x0, y0), [cc, d] = P(x1, y1); R(s, Math.min(a, cc), Math.min(b, d), Math.abs(cc - a) + 1, Math.abs(d - b) + 1, col); };
  const seg = (x0, y0, x1, y1, col, w = 3) => { const [a, b] = P(x0, y0), [cc, d] = P(x1, y1); const n = Math.max(Math.abs(cc - a), Math.abs(d - b), 1); for (let i = 0; i <= n; i++) R(s, a + (cc - a) * i / n, b + (d - b) * i / n, w, w, col); };
  const limb = (hx, hy, a1, l1, a2, l2, cU, cL) => { const kx = hx + Math.sin(a1) * l1, ky = hy + Math.cos(a1) * l1, fx = kx + Math.sin(a2) * l2, fy = ky + Math.cos(a2) * l2; seg(hx, hy, kx, ky, cU); seg(kx, ky, fx, fy, cL); return [fx, fy]; };
  const L = look, by = pose.bob || 0, SHOE = RAMPS.hair[1];
  limb(-0.5, -15 + by, pose.armB, 4, pose.armB + pose.elB, 4, L.shirt2, L.skin2);
  const fb = limb(-0.5, -9 + by, pose.legB, 4.5, pose.legB - pose.knB, 4.5, L.pants, L.pants); box(fb[0] - 1, fb[1] - 1, fb[0] + 2, fb[1], SHOE);
  box(-3, -16 + by, 3, -9 + by, L.shirt); box(-3, -16 + by, -2, -9 + by, L.shirt2); box(-3, -9 + by, 3, -9 + by, RAMPS.hair[2]);
  const ff = limb(0.5, -9 + by, pose.legF, 4.5, pose.legF - pose.knF, 4.5, L.pants, L.pants); box(ff[0] - 1, ff[1] - 1, ff[0] + 2, ff[1], SHOE);
  if (L.scarf) { box(-3, -17 + by, 3, -16 + by, RAMPS.red[2]); for (let i = 0; i < 4; i++) box(-4 - i, -17 + by + Math.round(i * 0.5), -4 - i, -16 + by + Math.round(i * 0.5), i % 2 ? RAMPS.red[1] : RAMPS.red[2]); }
  const hy = -18 + by;
  if (L.style === 'long') box(-5, hy - 9, -2, hy + 2, L.hair);   // hair down the back
  box(-4, hy - 8, 4, hy, L.skin); box(-4, hy - 1, 4, hy, L.skin2);
  // hair styles
  if (L.style === 'hero') { box(-5, hy - 10, 4, hy - 7, L.hair); box(-5, hy - 7, -3, hy - 3, L.hair); box(2, hy - 8, 4, hy - 7, L.hair); box(-1, hy - 11, 1, hy - 10, L.hair); box(1, hy - 12, 1, hy - 11, L.hair2); box(-4, hy - 10, 3, hy - 10, L.hair2); }
  if (L.style === 'long') { box(-5, hy - 10, 4, hy - 7, L.hair); box(-5, hy - 7, -3, hy - 1, L.hair); box(3, hy - 8, 4, hy - 7, L.hair); box(-4, hy - 10, 2, hy - 10, L.hair2); }
  if (L.style === 'cap') { box(-5, hy - 10, 4, hy - 7, L.hair); box(2, hy - 8, 7, hy - 7, L.hair); box(-4, hy - 10, 3, hy - 10, L.hair2); box(-5, hy - 6, -4, hy - 4, RAMPS.hair[3]); }
  if (L.style === 'bun') { box(-5, hy - 10, 4, hy - 7, L.hair); box(-5, hy - 7, -3, hy - 3, L.hair); box(-4, hy - 13, -1, hy - 10, L.hair); box(-4, hy - 10, 3, hy - 10, L.hair2); }
  if (L.style === 'short') { box(-5, hy - 9, 4, hy - 7, L.hair); box(-5, hy - 7, -4, hy - 4, L.hair); }
  if (o.hairUp) for (let i = -4; i <= 3; i += 2) box(i, hy - 14 - (i & 1), i, hy - 10, L.hair);
  // eyes
  const eyes = o.eyes || 'normal';
  if (eyes === 'normal' || eyes === 'wide') { box(1, hy - 6, 3, hy - 3, C.white); box(2, hy - 5, 3, hy - 3, RAMPS.teal[2]); box(3, hy - 5, 3, hy - 4, C.ink); box(2, hy - 5, 2, hy - 5, C.white); if (eyes === 'wide') box(1, hy - 7, 3, hy - 7, C.white); }
  if (eyes === 'squint') box(1, hy - 4, 3, hy - 4, C.ink);
  if (eyes === 'closed') { box(1, hy - 4, 3, hy - 4, C.ink); box(1, hy - 5, 1, hy - 5, C.ink); }
  if (eyes === 'dizzy') { const k = Math.floor((o.t || 0) * 10) % 4; box(1, hy - 6, 3, hy - 3, C.white); box(1 + (k % 2) * 2, hy - 6 + (k > 1 ? 2 : 0), 1 + (k % 2) * 2, hy - 5 + (k > 1 ? 2 : 0), C.ink); }
  box(1, hy - 7, 3, hy - 7, RAMPS.hair[1]);
  // mouth
  const m = o.mouth || 'none';
  if (m === 'o') box(2, hy - 2, 3, hy - 1, RAMPS.red[1]); else if (m === 'smile') box(1, hy - 2, 3, hy - 2, RAMPS.red[1]); else if (m === 'flat') box(1, hy - 2, 3, hy - 2, RAMPS.skin[1]); else box(0, hy - 2, 0, hy - 2, RAMPS.red[3]);
  // props
  if (o.antenna != null) { box(-5, hy - 9, 4, hy - 9, RAMPS.metal[3]); seg(0, hy - 10, 0, hy - 17, RAMPS.metal[3], 1); box(-1, hy - 19, 1, hy - 17, o.antenna > 0.5 ? RAMPS.red[3] : o.antenna > 0.1 ? RAMPS.gold[3] : RAMPS.metal[2]); }
  limb(0.5, -15 + by, pose.armF, 4, pose.armF + pose.elF, 4, L.shirt, L.skin);
  if (o.phone) { const [fx, fy] = P(Math.sin(pose.armF) * 4 + Math.sin(pose.armF + pose.elF) * 4 + 0.5, -15 + by + Math.cos(pose.armF) * 4 + Math.cos(pose.armF + pose.elF) * 4); R(s, fx, fy - 3, 2, 4, C.ink); R(s, fx, fy - 2, 2, 2, o.phone > 1 ? RAMPS.teal[4] : RAMPS.teal[2]); }
  if (o.implant) { box(-3, hy - 10, 0, hy - 9, RAMPS.metal[3]); box(-2, hy - 11, -1, hy - 11, RAMPS.gold[3]); }
  if (o.clip) { const [fx, fy] = P(4, -12 + by); R(s, fx, fy - 4, 4, 6, RAMPS.bone[2]); R(s, fx + 1, fy - 5, 2, 1, RAMPS.metal[2]); }
  // outline
  const img = s.getImageData(0, 0, SW, SH), d = img.data, out = new Uint8ClampedArray(d);
  for (let yy = 1; yy < SH - 1; yy++) for (let xx = 1; xx < SW - 1; xx++) { const i = (yy * SW + xx) * 4; if (d[i + 3]) continue; if (d[i + 7] || d[i - 1] || d[i + SW * 4 + 3] || d[i - SW * 4 + 3]) { out[i] = 11; out[i + 1] = 10; out[i + 2] = 24; out[i + 3] = 255; } }
  img.data.set(out); s.putImageData(img, 0, 0);
  c.save(); if (flip) { c.translate(Math.round(x), 0); c.scale(-1, 1); c.drawImage(spr, -SW / 2, Math.round(y) - SH + 4); } else c.drawImage(spr, Math.round(x) - SW / 2, Math.round(y) - SH + 4); c.restore();
  return [Math.round(x) + (flip ? -1 : 1), Math.round(y) - 45];   // top of the head
}

// ---------- backgrounds ----------
export function nightSky(c, scroll = 0, t = 0) {
  for (let y = 0; y < LH; y++) { const k = y / FLOOR; R(c, 0, y, LW, 1, k < 0.45 ? C.ink : RAMPS.ink[1]); for (let x = (y & 1); x < LW; x += 2) if (k > 0.3 && k < 0.8 && bayer(x, y) < (k - 0.3) * 1.4 && bayer(x, y) > (k - 0.3) * 1.4 - 0.12) R(c, x, y, 1, 1, RAMPS.ink[2]); }
  const r = rng(5); for (let i = 0; i < 60; i++) { const x = (r() * 200 - scroll * 0.05) % LW, y = r() * 130; R(c, (x + LW) % LW, y, 1, 1, Math.sin(t * 2.5 + i * 1.7) > 0.75 ? C.white : i % 3 ? RAMPS.lav[0] : RAMPS.lav[1]); }
  const mx = 142, my = 54; disc(c, mx, my, 12, RAMPS.ink[2], 0.5); disc(c, mx, my, 8, RAMPS.lav[0], 0.6); disc(c, mx, my, 6, RAMPS.bone[2]); R(c, mx - 3, my - 2, 2, 2, RAMPS.bone[1]); R(c, mx + 2, my + 1, 2, 1, RAMPS.bone[1]);
}
export function city(c, scroll = 0, dim = 0) {
  const base = FLOOR;
  for (let x = 0; x < LW; x++) { const wx = x + scroll * 0.15, h = 46 + Math.sin(wx * 0.026) * 12 + Math.sin(wx * 0.083) * 4; R(c, x, base - 24 - h, 1, h + 24, RAMPS.ink[2]); }
  for (let k = 0; k < 30; k++) { const rr = rng(k * 31 + 7), w = 12 + Math.floor(rr() * 12), h = 40 + Math.floor(rr() * 70), x = Math.round(((k * 19 + rr() * 6 - scroll * 0.4) % 570 + 570) % 570 - 40);
    if (x > LW + 10 || x + w < -10) continue;
    R(c, x, base - 10 - h, w, h + 10, RAMPS.ink[3]); R(c, x, base - 10 - h, w, 1, RAMPS.lav[0]); if (k % 4 === 0) { R(c, x + (w >> 1), base - 16 - h, 1, 6, RAMPS.ink[3]); R(c, x + (w >> 1), base - 17 - h, 1, 1, RAMPS.red[2]); }
    for (let wy = base - 7 - h; wy < base - 12; wy += 4) for (let wxx = x + 2; wxx < x + w - 2; wxx += 3) if (rr() < 0.3 * (1 - dim)) R(c, wxx, wy, 2, 2, rr() < 0.15 ? RAMPS.teal[3] : RAMPS.gold[2]); }
}
export function streetFloor(c, scroll = 0) {
  // sidewalk tiles, curb, asphalt with lane dashes
  for (let y = FLOOR; y < FLOOR + 14; y++) for (let x = 0; x < LW; x++) { const tx = Math.floor((x + scroll) / 12), ty = Math.floor((y - FLOOR) / 7); const grout = (x + scroll) % 12 === 0 || (y - FLOOR) % 7 === 0; R(c, x, y, 1, 1, grout ? RAMPS.ink[3] : (tx + ty) % 2 ? RAMPS.lav[0] : RAMPS.metal[1]); }
  R(c, 0, FLOOR + 14, LW, 2, RAMPS.metal[2]); R(c, 0, FLOOR + 16, LW, LH - FLOOR - 16, RAMPS.ink[2]);
  for (let x = -((scroll * 1.0) % 24); x < LW; x += 24) R(c, x, FLOOR + 34, 12, 2, RAMPS.gold[1]);
  R(c, 0, LH - 30, LW, 30, RAMPS.ink[1]);
}
export function lamp(c, x, on = 1, t = 0) { R(c, x, FLOOR - 52, 2, 52, RAMPS.ink[3]); R(c, x - 4, FLOOR - 54, 10, 3, RAMPS.ink[3]); R(c, x - 3, FLOOR - 51, 8, 2, on ? RAMPS.gold[3] : RAMPS.metal[2]); if (on) for (let y = 0; y < 40; y++) for (let k = -y / 3; k < y / 3; k++) if (bayer(x + k & 63, FLOOR - 49 + y & 63) < 0.08) R(c, x + 1 + k, FLOOR - 49 + y, 1, 1, RAMPS.gold[1]); }
export function car(c, x, col, t) {
  const y = FLOOR + 30; R(c, x, y - 12, 44, 9, col); R(c, x + 8, y - 19, 26, 8, col); R(c, x + 11, y - 17, 9, 5, RAMPS.blue[1]); R(c, x + 22, y - 17, 9, 5, RAMPS.blue[1]); R(c, x + 41, y - 10, 3, 3, RAMPS.gold[4]); R(c, x, y - 10, 2, 3, RAMPS.red[2]);
  for (const wx of [x + 9, x + 34]) { disc(c, wx, y - 3, 4, C.ink); disc(c, wx, y - 3, 2, RAMPS.metal[2]); }
  R(c, x - 1, y - 20, 46, 1, C.ink);
}
// ---------- icons for the cards ----------
export function globe(c, x, y, r, t) { disc(c, x, y, r, RAMPS.blue[2]); for (let yy = -r; yy <= r; yy++) for (let xx = -r; xx <= r; xx++) if (xx * xx + yy * yy <= r * r && Math.sin((xx + t * 5) * 0.5) + Math.cos(yy * 0.6 + xx * 0.15) > 0.9) R(c, x + xx, y + yy, 1, 1, RAMPS.green[1]); ring(c, x, y, r, r, C.ink, 0.1); }
export function brainIcon(c, x, y, r) { disc(c, x, y, r, RAMPS.red[3]); for (let k = 0; k < 5; k++) line(c, x - r + 2 + k * (r / 2.5), y - r + 3, x - r + 4 + k * (r / 2.5), y + r - 3, RAMPS.red[2]); R(c, x - 1, y - r + 1, 2, 2 * r - 2, RAMPS.red[1]); }
export function mriIcon(c, x, y, r) { disc(c, x, y, r, RAMPS.metal[3]); disc(c, x, y, Math.round(r * 0.5), RAMPS.ink[1]); R(c, x - r - 4, y + r * 0.3, 2 * r + 8, 3, RAMPS.bone[2]); }
export function apple(c, x, y) { disc(c, x, y, 4, RAMPS.red[2]); R(c, x - 2, y - 2, 2, 2, RAMPS.red[3]); R(c, x, y - 7, 1, 3, RAMPS.hair[2]); R(c, x + 1, y - 7, 3, 2, RAMPS.green[1]); }

// ---------- more props ----------
export function shops(c, t) {
  const base = FLOOR, list = [[4, 54, RAMPS.red[2], RAMPS.gold[3]], [62, 56, RAMPS.teal[2], RAMPS.bone[3]], [122, 54, RAMPS.gold[2], RAMPS.red[3]]];
  for (const [x, w, aw, glow] of list) {
    R(c, x, base - 58, w, 58, RAMPS.ink[3]); R(c, x, base - 58, w, 2, RAMPS.lav[0]);
    R(c, x + 4, base - 50, w - 8, 9, C.ink); R(c, x + 5, base - 49, w - 10, 7, RAMPS.ink[2]);            // sign plate
    for (let k = 0; k < w; k += 6) R(c, x + k, base - 39, 3, 6, k % 12 ? aw : RAMPS.bone[2]);              // awning stripes
    R(c, x, base - 33, w, 1, C.ink);
    R(c, x + 4, base - 30, w - 20, 22, glow); for (let yy = base - 30; yy < base - 8; yy++) for (let xx = x + 4; xx < x + w - 16; xx++) if (bayer(xx & 63, yy & 63) < 0.35) R(c, xx, yy, 1, 1, RAMPS.gold[1]);
    R(c, x + w - 13, base - 30, 9, 30, RAMPS.hair[1]); R(c, x + w - 6, base - 16, 1, 2, RAMPS.gold[3]);   // door
    for (let yy = base - 8; yy < base + 20; yy++) for (let xx = x; xx < x + w; xx++) if (bayer(xx & 63, yy & 63) < 0.12 * (1 - (yy - base + 8) / 28)) R(c, xx, yy, 1, 1, glow);   // light spill
  }
}
export function compass(c, x, y, r, ang, t) {
  disc(c, x, y, r + 2, C.ink); disc(c, x, y, r + 1, RAMPS.gold[1]); disc(c, x, y, r, RAMPS.bone[3]);
  for (let k = 0; k < 8; k++) { const a = k * Math.PI / 4; R(c, x + Math.cos(a) * (r - 2), y + Math.sin(a) * (r - 2), 1, 1, k % 2 ? RAMPS.metal[2] : C.ink); }
  const dx = Math.sin(ang), dy = -Math.cos(ang);
  for (let k = 0; k < r - 3; k++) { R(c, x + dx * k, y + dy * k, 2, 2, RAMPS.red[2]); R(c, x - dx * k, y - dy * k, 2, 2, RAMPS.metal[2]); }
  R(c, x - 1, y - 1, 3, 3, C.ink);
}
export function everest(c, cx, top, base, t) {
  for (let y = top; y < base; y++) { const k = (y - top) / (base - top), w = Math.round(6 + k * 150 + Math.sin(y * 0.3) * 3 * k);
    for (let x = cx - w / 2; x < cx + w / 2; x++) { const snow = k < 0.32 && (x - cx) * 0.6 + y * 0.3 < top + 30 + Math.sin(x * 0.5) * 4 + k * 60;
      R(c, x, y, 1, 1, snow ? (x < cx ? RAMPS.bone[2] : RAMPS.bone[3]) : x < cx ? RAMPS.metal[1] : RAMPS.metal[2]); } }
}
export function padlock(c, x, y, open) { R(c, x - 6, y, 12, 10, RAMPS.gold[2]); R(c, x - 6, y + 8, 12, 2, RAMPS.gold[1]); R(c, x - 1, y + 3, 2, 4, C.ink);
  const sh = open ? -4 : 0; R(c, x - 4 + sh, y - 6, 2, 6, RAMPS.metal[3]); R(c, x + 2 + sh, y - 6 - (open ? 3 : 0), 2, 6 + (open ? 3 : 0), RAMPS.metal[3]); R(c, x - 4 + sh, y - 8 - (open ? 3 : 0), 8, 2, RAMPS.metal[3]); }
export function monitor(c, x, y, w, h) { R(c, x - 1, y - 1, w + 2, h + 2, C.ink); R(c, x, y, w, h, RAMPS.metal[3]); R(c, x + 2, y + 2, w - 4, h - 6, C.ink); R(c, x + w / 2 - 2, y + h, 4, 4, RAMPS.metal[2]); R(c, x + w / 2 - 6, y + h + 4, 12, 2, RAMPS.metal[2]); }
export function brainSlice(c, x, y, r, t, seed) { disc(c, x, y, r, RAMPS.ink[2]); disc(c, x, y, r - 1, RAMPS.metal[1]); const g = rng(seed); for (let k = 0; k < 14; k++) { const a = g() * 6.28, d = g() * (r - 3), on = Math.sin(t * 3 + k) > 0.3; R(c, x + Math.cos(a) * d, y + Math.sin(a) * d, 2, 2, on ? RAMPS.gold[3] : RAMPS.red[1]); } }
