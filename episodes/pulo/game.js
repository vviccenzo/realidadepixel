// The game view (top half): a night platformer in pixel art. Parallax sky, city and hills, tiled ground with a pit,
// the series' hero as an animated sprite with outline, dust, a chest with coins, and the teaching overlays
// (trail, velocity arrows, ruler, ground-check gizmo, the step graph, the SPACE key).
import { C, RAMPS, bayer } from '../../common/palette.js';
import { drawText, textWidth } from '../../common/font.js';
import { simulate, simTime, LEVELS, G, DT } from './physics.js';
import { TAKES, CAPS, UNITY, MARK, CH } from './script.js';

const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const sm = u => { u = cl(u); return u * u * (3 - 2 * u); };
const R = (ctx, x, y, w, h, col) => { ctx.fillStyle = col; ctx.fillRect(Math.round(x), Math.round(y), Math.round(w), Math.round(h)); };
const disc = (ctx, x, y, r, col, dith = 1) => { for (let yy = -r; yy <= r; yy++) for (let xx = -r; xx <= r; xx++) if (xx * xx + yy * yy <= r * r + r * 0.5 && (dith >= 1 || bayer(Math.round(x) + xx, Math.round(y) + yy) < dith)) R(ctx, x + xx, y + yy, 1, 1, col); };
function line(ctx, x0, y0, x1, y1, col, w = 1, dash = 0) { const n = Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0), 1); for (let i = 0; i <= n; i++) { if (dash && Math.floor(i / dash) % 2) continue; R(ctx, x0 + (x1 - x0) * i / n - (w > 1 ? 1 : 0), y0 + (y1 - y0) * i / n - (w > 1 ? 1 : 0), w, w, col); } }
function out(ctx, s, x, y, col, sc = 1) { for (const [dx, dy] of [[-1, 0], [1, 0], [0, -1], [0, 1], [-1, -1], [1, 1], [-1, 1], [1, -1]]) drawText(ctx, s, x + dx, y + dy, C.ink, sc); drawText(ctx, s, x, y, col, sc); }
function rng(seed) { let s = seed >>> 0; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); }

export const GV = { x: 0, y: 74, w: 360, h: 262 };
// the world is drawn at half resolution (180 x 131) and blown up 2x: one chunky pixel grid for the game art
const LW = 180, LH = 131, PPM = 11, GROUND = 104;
let low = null, lctx = null;
const FX = x => Math.round(x * 2), FY = y => Math.round(GV.y + y * 2);
const COLS = { white: C.white, gold: RAMPS.gold[3], teal: RAMPS.teal[3], red: RAMPS.red[3], green: RAMPS.green[2], cream: C.cream };

// ---------- the hero sprite (procedural parts -> outline), feet at the origin, facing right ----------
let spr = null, sctx = null;
function heroSprite(pose) {
  if (!spr) { spr = document.createElement('canvas'); spr.width = 48; spr.height = 48; sctx = spr.getContext('2d'); }
  const c = sctx; c.clearRect(0, 0, 48, 48);
  const ox = 24, oy = 44, sx = pose.sx || 1, sy = pose.sy || 1;
  const P = (x, y) => [ox + Math.round(x * sx), oy + Math.round(y * sy)];
  const box = (x0, y0, x1, y1, col) => { const [a, b] = P(x0, y0), [cc, d] = P(x1, y1); R(c, Math.min(a, cc), Math.min(b, d), Math.abs(cc - a) + 1, Math.abs(d - b) + 1, col); };
  const seg = (x0, y0, x1, y1, col, w = 2) => { const [a, b] = P(x0, y0), [cc, d] = P(x1, y1); const n = Math.max(Math.abs(cc - a), Math.abs(d - b), 1); for (let i = 0; i <= n; i++) R(c, a + (cc - a) * i / n, b + (d - b) * i / n, w, w, col); };
  const limb = (hx, hy, a1, l1, a2, l2, cUp, cLow, w = 2) => { const kx = hx + Math.sin(a1) * l1, ky = hy + Math.cos(a1) * l1, fx = kx + Math.sin(a2) * l2, fy = ky + Math.cos(a2) * l2; seg(hx, hy, kx, ky, cUp, w); seg(kx, ky, fx, fy, cLow, w); return [fx, fy]; };
  const by = pose.bob || 0;
  const PANTS = RAMPS.blue[0], PANTS2 = RAMPS.blue[1], SHIRT = RAMPS.blue[3], SHIRT2 = RAMPS.blue[2], SKIN = RAMPS.skin[3], SKIN2 = RAMPS.skin[2], HAIR = RAMPS.hair[3], HAIR2 = RAMPS.hair[2], SHOE = RAMPS.hair[1];
  // back arm & leg
  limb(-0.5, -15 + by, pose.armB, 4, pose.armB + pose.elB, 4, SHIRT2, SKIN2);
  const fb = limb(-0.5, -9 + by, pose.legB, 4.5, pose.legB - pose.knB, 4.5, PANTS, PANTS); box(fb[0] - 1, fb[1] - 1, fb[0] + 2, fb[1], SHOE);
  // torso + belt
  box(-3, -16 + by, 3, -9 + by, SHIRT); box(-3, -16 + by, -2, -9 + by, SHIRT2); box(-3, -9 + by, 3, -9 + by, RAMPS.hair[2]); box(0, -9 + by, 1, -9 + by, RAMPS.gold[2]);
  // front leg
  const ff = limb(0.5, -9 + by, pose.legF, 4.5, pose.legF - pose.knF, 4.5, PANTS2, PANTS2); box(ff[0] - 1, ff[1] - 1, ff[0] + 2, ff[1], SHOE);
  // scarf + tail that streams back with speed
  box(-3, -17 + by, 3, -16 + by, RAMPS.red[2]); const st = pose.scarf || 0;
  for (let i = 0; i < 5; i++) box(-4 - i, -17 + by + Math.round(Math.sin(i * 1.3 + (pose.ph || 0) * 2) * st + i * (1 - st) * 0.6), -4 - i, -16 + by + Math.round(Math.sin(i * 1.3 + (pose.ph || 0) * 2) * st + i * (1 - st) * 0.6), i % 2 ? RAMPS.red[1] : RAMPS.red[2]);
  // head: big, with the series' hair and the big teal eye
  const hy = -18 + by + (pose.headY || 0);
  box(-4, hy - 8, 4, hy, SKIN); box(-4, hy - 1, 4, hy, SKIN2);
  box(-5, hy - 10, 4, hy - 7, HAIR); box(-5, hy - 7, -3, hy - 3, HAIR); box(2, hy - 8, 4, hy - 7, HAIR); box(-1, hy - 11, 1, hy - 10, HAIR); box(1, hy - 12, 1, hy - 11, HAIR2);
  box(-4, hy - 10, 3, hy - 10, HAIR2);
  box(1, hy - 6, 3, hy - 3, C.white); box(2, hy - 5, 3, hy - 3, RAMPS.teal[2]); box(3, hy - 5, 3, hy - 4, C.ink); box(2, hy - 5, 2, hy - 5, C.white);
  box(1, hy - 7, 3, hy - 7, RAMPS.hair[1]);   // brow
  box(0, hy - 2, 0, hy - 2, RAMPS.red[3]); box(3, hy - 1, 3, hy - 1, RAMPS.skin[1]);
  // front arm
  limb(0.5, -15 + by, pose.armF, 4, pose.armF + pose.elF, 4, SHIRT, SKIN);
  // 1 px dark outline around everything
  const img = c.getImageData(0, 0, 48, 48), d = img.data, o = new Uint8ClampedArray(d);
  for (let y = 1; y < 47; y++) for (let x = 1; x < 47; x++) { const i = (y * 48 + x) * 4; if (d[i + 3]) continue;
    if (d[i + 7] || d[i - 1] || d[i + 48 * 4 + 3] || d[i - 48 * 4 + 3]) { o[i] = 11; o[i + 1] = 10; o[i + 2] = 24; o[i + 3] = 255; } }
  img.data.set(o); c.putImageData(img, 0, 0);
  return spr;
}
function poseFor(s, tAbs, take) {
  const ph = s.x * 2.6, run = s.grounded && Math.abs(s.vx) > 0.4;
  const ev = s.events, T = s.T;
  const lastLand = ev.filter(e => e.type === 'land').pop(), lastJump = ev.filter(e => e.type === 'jump').pop();
  const land = lastLand && T - lastLand.t < 0.14 ? 1 - (T - lastLand.t) / 0.14 : 0, take0 = lastJump && T - lastJump.t < 0.1 && !s.grounded ? 1 : 0;
  if (!s.grounded) {
    const up = s.vy > 0.6, k = cl(-s.vy / 8);
    return up ? { legF: 0.9, knF: 1.6, legB: 0.2, knB: 1.1, armF: 2.4, elF: 0.3, armB: -2.3, elB: -0.3, sx: take0 ? 0.85 : 1, sy: take0 ? 1.18 : 1, scarf: 0.4, ph: tAbs * 6 }
      : { legF: 0.35 + k * 0.2, knF: 0.4, legB: -0.25, knB: 0.6, armF: 2.6 + Math.sin(tAbs * 14) * 0.2 * k, elF: 0.4, armB: -2.6, elB: -0.4, scarf: 1, ph: tAbs * 8 };
  }
  if (land > 0) return { legF: 0.5, knF: 1.2, legB: -0.5, knB: 1.2, armF: 1.0, elF: 0.6, armB: -1.0, elB: -0.6, sx: 1 + 0.25 * land, sy: 1 - 0.22 * land, bob: 1, scarf: 0.2 };
  if (run) { const a = Math.sin(ph); return { legF: a * 0.75, knF: Math.max(0, -a) * 1.1 + 0.2, legB: -a * 0.75, knB: Math.max(0, a) * 1.1 + 0.2, armF: -a * 0.9, elF: -0.9, armB: a * 0.9, elB: -0.9, bob: Math.abs(Math.cos(ph)) > 0.7 ? 0 : -1, scarf: 1, ph: tAbs * 5 }; }
  const br = Math.sin(tAbs * 3) > 0.6 ? 1 : 0;
  return { legF: 0.12, knF: 0, legB: -0.12, knB: 0, armF: 0.15, elF: -0.2, armB: -0.15, elB: 0.2, bob: br, headY: 0, scarf: 0.15, ph: tAbs * 2 };
}

// ---------- world ----------
function sky(ctx, camX, camY, t) {
  for (let y = 0; y < LH; y++) { const k = y / LH; R(ctx, 0, y, LW, 1, k < 0.35 ? C.ink : RAMPS.ink[1]);
    for (let x = 0; x < LW; x++) if (k > 0.2 && k < 0.7 && bayer(x, y) < (k - 0.2) * 1.6 && bayer(x, y) > (k - 0.2) * 1.6 - 0.1) R(ctx, x, y, 1, 1, RAMPS.ink[2]); }
  const r = rng(5); for (let i = 0; i < 46; i++) { const x = r() * 220 - camX * PPM * 0.04, y = r() * 70 + camY * PPM * 0.05; const tw = Math.sin(t * 2.5 + i * 1.7) > 0.75; R(ctx, ((x % LW) + LW) % LW, y, 1, 1, tw ? C.white : i % 3 ? RAMPS.lav[0] : RAMPS.lav[1]); }
  // moon with a soft halo
  const mx = 148, my = 22 + camY * PPM * 0.08; disc(ctx, mx, my, 12, RAMPS.ink[2], 0.5); disc(ctx, mx, my, 8, RAMPS.lav[0], 0.6); disc(ctx, mx, my, 6, RAMPS.bone[2]); R(ctx, mx - 3, my - 2, 2, 2, RAMPS.bone[1]); R(ctx, mx + 2, my + 1, 2, 1, RAMPS.bone[1]); R(ctx, mx - 1, my + 3, 1, 1, RAMPS.bone[1]); R(ctx, mx + 2, my - 4, 2, 1, RAMPS.bone[3]);
}
function hills(ctx, camX, camY) {
  const base = GROUND + camY * PPM;
  // far mountains (parallax 0.15)
  for (let x = 0; x < LW; x++) { const wx = x + camX * PPM * 0.15, h = 34 + Math.sin(wx * 0.026) * 11 + Math.sin(wx * 0.083) * 4; R(ctx, x, base - 20 - h, 1, h + 20, RAMPS.ink[2]); if (Math.sin(wx * 0.026) > 0.85) R(ctx, x, base - 20 - h, 1, 1, RAMPS.ink[3]); }
  // city skyline (parallax 0.35)
  const r = rng(11);
  for (let k = 0; k < 40; k++) { const w = 9 + Math.floor(r() * 10), h = 14 + Math.floor(r() * 36), wx0 = k * 15 + r() * 5, x = Math.round(((wx0 - camX * PPM * 0.35) % 600 + 600) % 600 - 60), rr = rng(k * 31 + 7);
    if (x > LW + 10 || x + w < -10) continue;
    R(ctx, x, base - 14 - h, w, h + 14, RAMPS.ink[3]); R(ctx, x, base - 14 - h, w, 1, RAMPS.lav[0]); if (k % 4 === 0) R(ctx, x + Math.floor(w / 2), base - 18 - h, 1, 4, RAMPS.ink[3]);
    for (let wy = base - 11 - h; wy < base - 16; wy += 3) for (let wxx = x + 2; wxx < x + w - 2; wxx += 2) if (rr() < 0.3) R(ctx, wxx, wy, 1, 1, rr() < 0.15 ? RAMPS.teal[3] : RAMPS.gold[2]); }
  // near bushes/trees (parallax 0.65)
  const off = ((camX * PPM * 0.65) % 22 + 22) % 22, idx = Math.floor(camX * PPM * 0.65 / 22);
  for (let k = -1; k < 11; k++) { const x = Math.round(k * 22 - off), h = 7 + ((k + idx) * 7919 % 5 + 5) % 5;
    disc(ctx, x, base - 6 - h * 0.6, Math.round(h * 0.75), RAMPS.teal[0]); disc(ctx, x - 4, base - 4 - h * 0.3, Math.round(h * 0.55), RAMPS.teal[0]); disc(ctx, x + 1, base - 8 - h * 0.6, Math.round(h * 0.35), RAMPS.teal[1], 0.4); }
}
const sx = (wx, camX) => Math.round(LW / 2 + (wx - camX) * PPM), syy = (wy, camY) => Math.round(GROUND - (wy - camY) * PPM);
function ground(ctx, lv, camX, camY, t, tint) {
  const gy = syy(0, camY), pit = lv.pit;
  for (let x = 0; x < LW; x++) {
    const wx = camX + (x - LW / 2) / PPM;
    if (pit && wx > pit[0] && wx < pit[1]) { // the pit: dark shaft with spikes at the bottom
      for (let y = gy; y < LH; y++) R(ctx, x, y, 1, 1, (y - gy) < 3 ? RAMPS.ink[2] : C.ink);
      const sp = Math.floor((wx - pit[0]) * PPM) % 4; const sy0 = gy + 24; for (let k = 0; k < 3 - Math.abs(sp - 1.5) + 1; k++) R(ctx, x, sy0 - k, 1, 1, k < 2 ? RAMPS.metal[2] : RAMPS.metal[3]);
      continue;
    }
    const tx = Math.floor(wx * PPM) ;
    // grass top
    R(ctx, x, gy - 1, 1, 2, RAMPS.green[1]); if (((tx * 7) % 5 + 5) % 5 === 0) R(ctx, x, gy - 2, 1, 1, RAMPS.green[2]); if (((tx * 13) % 9 + 9) % 9 === 0) R(ctx, x, gy - 3, 1, 2, RAMPS.green[1]); R(ctx, x, gy + 1, 1, 1, RAMPS.green[0]);
    // dirt/brick tiles 14x14
    for (let y = gy + 1; y < LH; y++) {
      const ty = y - gy, row = Math.floor(ty / 5), off = row % 2 ? 5 : 0, mortar = ty % 5 === 0 || (((tx + off) % 11) + 11) % 11 === 0;
      let col = mortar ? RAMPS.hair[1] : ty < 6 ? RAMPS.hair[3] : RAMPS.hair[2];
      if (!mortar && bayer(tx & 7, y) < 0.1) col = RAMPS.hair[1];
      if (ty > 16) col = mortar ? RAMPS.hair[0] : bayer(tx & 7, y) < 0.5 ? RAMPS.hair[1] : RAMPS.hair[2];
      R(ctx, x, y, 1, 1, col);
    }
    if (pit && (Math.abs(wx - pit[0]) < 0.1 || Math.abs(wx - pit[1]) < 0.1)) for (let y = gy - 1; y < LH; y++) R(ctx, x, y, 1, 1, RAMPS.hair[0]);
    if (tint) { for (let y = gy - 2; y < gy + 6; y++) if (bayer(x, y) < 0.4 * tint) R(ctx, x, y, 1, 1, RAMPS.green[2]); }
  }
}
function chest(ctx, x, y, open, t) {
  R(ctx, x - 6, y - 7, 12, 7, RAMPS.hair[2]); R(ctx, x - 6, y - 7, 12, 1, RAMPS.hair[3]); R(ctx, x - 6, y - 1, 12, 1, RAMPS.hair[1]);
  R(ctx, x - 6, y - 7, 1, 7, RAMPS.gold[1]); R(ctx, x + 5, y - 7, 1, 7, RAMPS.gold[1]);
  if (!open) { R(ctx, x - 7, y - 11, 14, 5, RAMPS.hair[3]); R(ctx, x - 7, y - 11, 14, 1, RAMPS.gold[2]); R(ctx, x - 1, y - 8, 2, 3, RAMPS.gold[3]); }
  else { R(ctx, x - 7, y - 15, 14, 4, RAMPS.hair[3]); R(ctx, x - 7, y - 15, 14, 1, RAMPS.gold[2]); disc(ctx, x, y - 7, 4, RAMPS.gold[3], 0.6); R(ctx, x - 5, y - 8, 10, 2, RAMPS.gold[3]); }
  R(ctx, x - 7, y, 14, 1, C.ink);
}
// ---------- overlays ----------
function arrow(ctx, x, y, dx, dy, col) {
  const L = Math.hypot(dx, dy); if (L < 2) { R(ctx, x - 1, y - 1, 3, 3, col); return; }
  line(ctx, x, y, x + dx, y + dy, C.ink, 3); line(ctx, x, y, x + dx, y + dy, col, 1);
  const ux = dx / L, uy = dy / L, hx = x + dx, hy = y + dy;
  for (let k = 0; k < 4; k++) { R(ctx, hx - ux * k - uy * k, hy - uy * k + ux * k, 1, 1, col); R(ctx, hx - ux * k + uy * k, hy - uy * k - ux * k, 1, 1, col); }
}
function keycap(ctx, x, y, down, label = 'ESPAÇO') {
  const w = textWidth(label, 1) + 14;
  R(ctx, x - 1, y - 1, w + 2, 18, C.ink); R(ctx, x, y + (down ? 3 : 0), w, 14 - (down ? 3 : 0), down ? RAMPS.gold[2] : RAMPS.metal[3]); if (!down) R(ctx, x, y + 11, w, 3, RAMPS.metal[1]);
  drawText(ctx, label, x + 7, y + (down ? 6 : 3), C.ink, 1);
}
function chip(ctx, s, x, y, col) { const w = textWidth(s, 1) + 6; R(ctx, x - w / 2 - 1, y - 1, w + 2, 11, C.ink); R(ctx, x - w / 2, y, w, 9, col); drawText(ctx, s, x - w / 2 + 3, y + 1, C.ink, 1); }

// ---------- the frame ----------
function activeTakes(t) { return TAKES.filter(k => t >= k.on[0] && t < k.on[1]); }
export const ANCH = {};   // screen points for the editor links
export function drawGame(ctx, t) {
  if (!low) { low = document.createElement('canvas'); low.width = LW; low.height = LH; lctx = low.getContext('2d'); }
  const L = lctx;
  let takes = activeTakes(t);
  // the hook's rewind (3.3 -> 3.9): the failed take plays backwards, fast
  let rew = 0, takeT = t;
  if (t >= 3.3 && t < 3.9) { rew = (t - 3.3) / 0.6; takes = [TAKES[0]]; takeT = 3.2 - rew * 2.6; }
  const main = takes.find(k => k.show !== 'ghost') || takes[0];
  const lv = LEVELS[main?.level || 'B'];
  const st = main ? simulate(main, Math.max(takeT, main.t0)) : { x: 0, y: 0, vx: 0, vy: 0, grounded: true, events: [], trail: [], T: 0 };
  const fixed = ['ruler', 'gizmo', 'code', 'steps'].includes(main?.show);
  const camX = main?.level === 'A' ? Math.max(0.5, Math.min(st.x + 1.8, 40)) : fixed ? 2.2 : st.x + 2.2;
  const camY = Math.max(0, st.y - 6);
  // ---- world, low res ----
  sky(L, camX, camY, t); hills(L, camX, camY);
  const tint = t >= UNITY.layer && t < 105 ? sm((t - UNITY.layer) / 0.4) : 0;
  ground(L, lv, camX, camY, t, tint);
  const opened = main?.chest && lv.chest && st.grounded && st.x > lv.chest - 1.2;
  if (lv.chest) chest(L, sx(lv.chest, camX), syy(0, camY), opened ? 1 : 0, t);
  const hx = sx(st.x, camX), hy = syy(st.y, camY), show = main?.show;
  // contact shadow
  if (st.y > -0.3) { const w = Math.max(2, Math.round(6 - st.y * 0.8)); for (let x = -w; x <= w; x++) if (bayer(hx + x, syy(0, camY)) < 0.6) R(L, hx + x, syy(0, camY), 1, 1, RAMPS.hair[0]); }
  // 3 m line (ruler chapters)
  const showRuler = show === 'ruler' || (show === 'code' && t > MARK.f_h);
  if (showRuler) { const y3 = syy(3, camY); for (let x = 0; x < LW; x += 3) R(L, x, y3, 2, 1, RAMPS.gold[2]); const rx = hx + 16; for (let m = 0; m <= 4; m++) R(L, rx - 1, syy(m, camY), 3, 1, C.cream); R(L, rx, syy(4, camY), 1, syy(0, camY) - syy(4, camY), C.cream); }
  // trails (dots every 0.1 s of physics time) + velocity arrows
  const drawTrail = (s2, col, vel) => { for (const [tt, x, y, vy] of s2.trail) { const px = sx(x, camX), py = syy(y, camY) - 12; R(L, px - 1, py - 1, 3, 3, C.ink); R(L, px, py, 1, 1, col);
    if (vel) { const Lh = Math.round(vy * 1.4); if (Math.abs(Lh) > 1) { const y0 = py, y1 = py - Lh, c2 = vy > 0 ? RAMPS.teal[3] : RAMPS.red[3]; for (let y = Math.min(y0, y1); y <= Math.max(y0, y1); y++) R(L, px, y, 1, 1, c2); R(L, px - 1, y1 + (vy > 0 ? 1 : -1), 3, 1, c2); } } } };
  const ghosts = takes.filter(k => k.show === 'ghost').map(k => simulate(k, t));
  for (const g of ghosts) { drawTrail(g, RAMPS.lav[1]); const gs = heroSprite(poseFor(g, t)); const gx = sx(g.x, camX), gy = syy(g.y, camY);
    // ghost: dithered copy of the sprite
    const gd = gs.getContext('2d').getImageData(0, 0, 48, 48).data; for (let y = 0; y < 48; y++) for (let x = 0; x < 48; x++) if (gd[(y * 48 + x) * 4 + 3] && bayer(gx - 24 + x, gy - 44 + y) < 0.45) R(L, gx - 24 + x, gy - 44 + y, 1, 1, RAMPS.lav[1]); }
  if (show === 'trail' || show === 'vel' || show === 'tap') drawTrail(st, show === 'vel' ? C.white : RAMPS.gold[3], show === 'vel');
  // dust puffs on take-off and landing
  for (const e of st.events) { const a = (st.T - e.t) * 1.8; if (a < 0 || a > 0.6 || e.type === 'pit') continue; const x = sx(e.x, camX), y = syy(0, camY);
    for (let k = 0; k < 4; k++) { const dx = (k - 1.5) * (3 + a * 14); disc(L, x + dx, y - 1 - a * 5, Math.max(0, Math.round(2 - a * 3)), RAMPS.metal[3], 0.8 - a); } }
  // the hero
  const S = heroSprite(poseFor(st, t)); L.drawImage(S, hx - 24, hy - 44);
  // gizmos (Unity scene view style): collider box, ground check, gravity
  const gizC = show === 'gizmo' ? t >= UNITY.col : show === 'code';
  const gizG = show === 'gizmo' ? t >= UNITY.gc : show === 'code' ? t >= MARK.f_gc : false;
  if (gizC) { const c = RAMPS.green[2]; for (let x = hx - 5; x <= hx + 5; x++) { if (x % 2) continue; R(L, x, hy - 27, 1, 1, c); R(L, x, hy, 1, 1, c); } for (let y = hy - 27; y <= hy; y += 2) { R(L, hx - 5, y, 1, 1, c); R(L, hx + 5, y, 1, 1, c); } }
  if (gizG) { const ok = st.grounded, col = show === 'code' && t < MARK.gr ? RAMPS.lav[2] : ok ? RAMPS.green[2] : RAMPS.red[2]; for (let a = 0; a < 6.28; a += 0.4) R(L, hx + Math.round(Math.cos(a) * 3), hy + 1 + Math.round(Math.sin(a) * 2), 1, 1, col); }
  if (show === 'gizmo' && t >= UNITY.rb) { const c = RAMPS.red[3]; for (let y = 0; y < 9; y++) R(L, hx - 11, hy - 30 + y, 1, 1, c); R(L, hx - 12, hy - 22, 3, 1, c); R(L, hx - 11, hy - 21, 1, 1, c); }
  // chest coins
  if (opened) { const land = st.events.find(e => e.type === 'land'); const a = land ? Math.max(0, Math.min(st.T - land.t - 0.45, 1.3)) : 0; const cx = sx(lv.chest, camX), cy = syy(0, camY) - 9, r = rng(3);
    for (let i = 0; i < 12; i++) { const ang = -Math.PI * (0.15 + 0.7 * r()), sp = 18 + r() * 22, x = cx + Math.cos(ang) * sp * a, y = cy + Math.sin(ang) * sp * a + 34 * a * a; if (y < syy(0, camY)) R(L, x, y, 1 + (i % 2), 1 + (i % 2), i % 3 ? RAMPS.gold[3] : RAMPS.gold[4]); } }
  // rewind scanlines
  if (rew) for (let y = 0; y < LH; y += 3) R(L, 0, (y + Math.floor(t * 60)) % LH, LW, 1, RAMPS.lav[0]);
  ctx.imageSmoothingEnabled = false; ctx.drawImage(low, 0, 0, LW, LH, GV.x, GV.y, LW * 2, LH * 2);
  // ---- full-res overlays ----
  const HX = FX(hx), HY = FY(hy);
  ANCH.hero = [HX, HY - 30]; ANCH.feet = [HX, HY]; ANCH.vel = [HX + 16, HY - 30]; ANCH.ruler = [FX(hx + 16), FY(syy(3, camY))];
  if (showRuler) { const rx = FX(hx + 16); for (let m = 0; m <= 4; m++) drawText(ctx, m + ' M', rx + 8, FY(syy(m, camY)) - 3, C.cream, 1); out(ctx, '3 M', 10, FY(syy(3, camY)) - 12, RAMPS.gold[3], 1); }
  for (const g of ghosts) out(ctx, 'SEM', FX(sx(g.x, camX)) - 8, FY(syy(g.y, camY)) - 70, RAMPS.lav[2], 1);
  if (ghosts.length) out(ctx, 'COM', HX - 8, HY - 70, RAMPS.gold[3], 1);
  // readouts
  const box = (s2, y, col) => { R(ctx, 8, y, textWidth(s2, 1) + 8, 12, C.ink); drawText(ctx, s2, 12, y + 2, col, 1); };
  if (['vel', 'steps', 'ruler'].includes(show)) { const vy = st.grounded ? 0 : st.vy; box('V.Y ' + (vy >= 0 ? '+' : '') + vy.toFixed(1).replace('.', ',') + ' M/S', GV.y + GV.h - 18, vy > 0.05 ? RAMPS.teal[3] : vy < -0.05 ? RAMPS.red[3] : C.white);
    if (show === 'ruler') box('ALTURA ' + Math.max(0, st.y).toFixed(2).replace('.', ',') + ' M', GV.y + GV.h - 32, RAMPS.gold[3]);
    if (show === 'vel' && (main.timeScale || 1) < 1) { const s3 = 'CÂMERA LENTA'; drawText(ctx, s3, 352 - textWidth(s3, 1), GV.y + GV.h - 16, RAMPS.lav[2], 1); } }
  // input: the SPACE key and what the code does with the press
  if (main?.presses && (show === 'code' || show === 'tap' || show === 'gizmo')) {
    const tl = simTime(main, t), down = main.presses.some(([a, b]) => tl >= a && tl < b), lastP = main.presses.filter(([a]) => tl >= a).pop();
    keycap(ctx, 280, GV.y + GV.h - 24, down); ANCH.key = [300, GV.y + GV.h - 24];
    if (show === 'tap' && lastP) { const short = lastP[1] - lastP[0] < 0.5; out(ctx, short ? 'TOQUE' : 'SEGURA', 282, GV.y + GV.h - 38, short ? RAMPS.teal[3] : RAMPS.gold[3], 1); }
    if (show === 'code' && lastP && tl - lastP[0] < 1.0) {
      if (t >= MARK.in) chip(ctx, 'JUMPPRESSED = TRUE', HX, HY - 76, RAMPS.gold[3]); else out(ctx, '?', HX + 14, HY - 70, C.white, 2);
      if (t >= MARK.jv && t < MARK.apply) chip(ctx, 'V.Y = 7,67 (NÃO APLICADO)', HX, HY - 90, RAMPS.red[3]);
    }
  }
  if (st.events.some(e => e.type === 'pit') && st.y < -3 && !rew) out(ctx, 'X', HX - 8, FY(syy(0, camY)) + 20, RAMPS.red[2], 3);
  for (const cp of CAPS) if (t >= cp.t0 && t < cp.t1) caption(ctx, cp, t);
  if (rew) out(ctx, 'REBOBINANDO...', 16, GV.y + GV.h - 26, C.white, 2);
  // chapter pill slides in at each chapter
  const ch = CH.find(c => t >= c.t0 && t < c.t1); if (ch && t - ch.t0 < 2.5 && ch.n > 1) { const s4 = ch.n + ' · ' + ch.name, w = textWidth(s4, 2) + 12; const k = sm((t - ch.t0) / 0.25) * (1 - sm((t - ch.t0 - 2.2) / 0.3)); const x = -w + Math.round((w + 8) * k);
    R(ctx, x, GV.y + GV.h - 34, w, 20, RAMPS.gold[2]); R(ctx, x, GV.y + GV.h - 16, w, 2, RAMPS.gold[0]); drawText(ctx, s4, x + 6, GV.y + GV.h - 30, C.ink, 2); }
  R(ctx, 0, GV.y + GV.h, 360, 4, C.ink);
  return { st, main };
}
function caption(ctx, cp, t) {
  const age = t - cp.t0, left = cp.t1 - t; if (left < 0.1) return;
  let y = GV.y + (cp.big ? 14 : 12);
  cp.lines.forEach(([s, sc, col], i) => { if (age < i * 0.18) return; const pop = age - i * 0.18 < 0.06 ? 1 : 0, w = textWidth(s, sc + pop);
    out(ctx, s, Math.round(180 - w / 2), y - pop * 2, COLS[col], sc + pop); y += 7 * sc + 6; });
}
// the loop chapter: the jump as a staircase, one bar per physics step (drawn in the editor's free space)
export function drawSteps(ctx, t) {
  const tk = TAKES.find(k => k.id === 'loop'); if (t < tk.t0 || t >= tk.on[1]) return;
  const st = simulate(tk, t), x0 = 26, y0 = 496, W = 318, H = 78;
  R(ctx, x0 - 6, y0 - H - 14, W + 12, H + 26, RAMPS.ink[1]); drawText(ctx, 'Y DO PULO, PASSO A PASSO', x0, y0 - H - 10, RAMPS.lav[2], 1);
  const n = Math.floor(st.T / DT); let y = 0, v = tk.v0; const bw = W / 80;
  for (let i = 0; i <= Math.min(n, 79); i++) { const h = Math.max(0, y) * 25, px = x0 + i * bw;
    R(ctx, px, y0 - h, Math.max(2, Math.ceil(bw)), Math.max(1, h), i === n ? RAMPS.gold[2] : i % 2 ? RAMPS.teal[1] : RAMPS.teal[0]); R(ctx, px, y0 - h, Math.max(2, Math.ceil(bw)), 1, i === n ? RAMPS.gold[3] : RAMPS.teal[3]);
    v -= G * DT; y += v * DT; if (y < 0) break; }
  R(ctx, x0, y0, W, 1, C.cream);
  const cur = Math.min(n, 79); drawText(ctx, 'PASSO ' + cur, x0 + W - 60, y0 - H - 10, C.white, 1);
  ANCH.graph = [x0 + cur * bw, y0 - Math.max(0, st.y) * 25 - 4];
}
