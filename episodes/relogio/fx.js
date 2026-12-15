// Episode C 2D FX: the press flash and transformation burst, body heat glow.
import { C, RAMPS, bayer } from '../../common/palette.js';
import { rect } from '../../common/hud.js';
import { PRESS, MORPH } from './timeline.js';

export function drawFX(ctx, t, mech, st, T) {
  if (T) drawStepRing(ctx, t, T, mech);
  // press: the watch face flashes, a ring of light expands over the body
  if (t >= PRESS - 0.3 && t < MORPH[1] + 0.3) {
    const w = mech.project('watchPt'), u = (t - PRESS) / (MORPH[1] - PRESS);
    if (t < PRESS) { const r = 3 + Math.floor((t - PRESS + 0.3) * 20); for (let y = -r; y <= r; y++) for (let x = -r; x <= r; x++) if (x * x + y * y <= r * r && bayer(w.x + x, w.y + y) < 0.6) rect(ctx, w.x + x, w.y + y, 1, 1, RAMPS.teal[4]); }
    else {
      const R = Math.round(8 + u * 220);
      for (let k = 0; k < 160; k++) { const a = k / 160 * Math.PI * 2; for (const dr of [0, 3, 6]) { const x = Math.round(w.x + Math.cos(a) * (R - dr)), y = Math.round(w.y + Math.sin(a) * (R - dr) * 1.2); if (bayer(x, y) < 0.8 - dr * 0.1) rect(ctx, x, y, 2, 2, dr ? RAMPS.teal[3] : RAMPS.bone[3]); } }
    }
  }
  // overheating body: dithered red glow over the silhouette area
  if (t >= 25 && t < 31) {
    const c = mech.project('chestH'), k = Math.min(1, (t - 25) / 2);
    for (let y = -90; y <= 150; y++) for (let x = -40; x <= 40; x++) {
      const d = (x * x) / 1600 + (y - 30) * (y - 30) / 14400;
      if (d < 1 && bayer(c.x + x, c.y + y) < k * 0.6 * (1 - d)) rect(ctx, c.x + x, c.y + y, 1, 1, RAMPS.gold[4]);
    }
  }
}

// ---------- didactic overlays (drawn on top of the HUD layer, in fixed free areas) ----------
import { text } from '../../common/hud.js';
import { textWidth } from '../../common/font.js';
import { C as UI } from '../../common/palette.js';
const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const box = (ctx, x, y, w, h, edge) => { rect(ctx, x, y, w, h, edge); rect(ctx, x + 1, y + 1, w - 2, h - 2, UI.ink); };

// chapter 1: mass in 70 kg crates, x1 -> x3
function crates(ctx, t) {
  const t0 = 5.0, t1 = 7.3; if (t < t0 || t >= t1) return;
  const X = 194, Y = 372, cw = 32, ch = 26;
  box(ctx, X - 4, Y - 46, 112, 96, UI.goldD);
  text(ctx, '1 CAIXA = 70 KG', X + 2, Y - 40, UI.cream, 1);
  for (let i = 0; i < 3; i++) {
    const ti = t0 + 0.25 + i * 0.45, u = cl((t - ti) / 0.28); if (t < ti) continue;
    const x = X + i * (cw + 3), y = Y - Math.round(34 * (1 - u) * (1 - u)) + (u >= 1 && t - ti < 0.4 ? Math.round(2 * Math.sin((t - ti - 0.28) * 40) * (0.4 - (t - ti)) * 5) : 0);
    rect(ctx, x, y, cw, ch, RAMPS.gold[1]); rect(ctx, x + 2, y + 2, cw - 4, ch - 4, i ? RAMPS.gold[2] : RAMPS.skin[2]);
    for (const yy of [y + 8, y + 16]) rect(ctx, x + 2, yy, cw - 4, 1, RAMPS.gold[1]);
    rect(ctx, x + 4, y + 9, cw - 8, 7, UI.ink); text(ctx, '70', x + cw / 2 - 6, y + 9, UI.cream, 1);
  }
  text(ctx, 'VOCÊ', X + 4, Y + ch + 4, UI.creamS, 1);
  if (t > t0 + 1.6) { const s = 'TOTAL 210 KG'; text(ctx, s, X + 2, Y + ch + 14, UI.yellow, 1); text(ctx, '3X', X + 78, Y + ch + 4, UI.yellow, 2, true); }
}

// chapter 4: thermometer 37 -> 100 °C, then boiling water counter
function thermo(ctx, t) {
  const t0 = 25.0, t1 = 31.0; if (t < t0 || t >= t1) return;
  const X = 262, Y = 320, Hh = 126;
  const temp = 37 + 63 * (1 - Math.pow(1 - cl((t - t0 - 0.3) / 2.6), 2));
  box(ctx, X - 10, Y - 22, 50, Hh + 64, UI.goldD);
  text(ctx, '°C', X + 6, Y - 16, UI.cream, 1);
  rect(ctx, X + 6, Y, 12, Hh, RAMPS.ink[3]); rect(ctx, X + 8, Y + 2, 8, Hh - 4, UI.ink);
  const lv = Math.round((Hh - 6) * (temp - 30) / 75), col = temp > 90 ? RAMPS.red[3] : temp > 60 ? RAMPS.red[2] : RAMPS.gold[3];
  rect(ctx, X + 8, Y + Hh - 2 - lv, 8, lv, col);
  for (let r = -8; r <= 8; r++) for (let c = -8; c <= 8; c++) if (r * r + c * c <= 64) rect(ctx, X + 12 + c, Y + Hh + 6 + r, 1, 1, col);
  for (const [v, lab] of [[37, '37'], [100, '100']]) { const y = Y + Hh - 2 - Math.round((Hh - 6) * (v - 30) / 75); rect(ctx, X + 19, y, 4, 1, UI.cream); text(ctx, lab, X + 24 - (lab.length > 2 ? 4 : 0), y - 3, UI.creamS, 1); }
  const s = Math.round(temp) + '°'; text(ctx, s, X + 12 - Math.round(textWidth(s, 1) / 2), Y + Hh + 20, UI.cream, 1);
  // boiling: bubbles in the bulb + water counter
  if (temp > 99) {
    const u = cl((t - 28.0) / 2.2), kg = (2 * u).toFixed(1).replace('.', ',');
    for (let i = 0; i < 4; i++) { const ph = ((t * 3 + i * 0.27) % 1); rect(ctx, X + 9 + i * 2, Y + Hh - 4 - Math.round(ph * 30), 2, 2, UI.cream); }
    text(ctx, 'FERVE', X - 6, Y + Hh + 32, RAMPS.red[3], 1);
    text(ctx, (u < 1 ? kg : '2 A 10') + ' KG', X - 6, Y + Hh + 42 - (u < 1 ? 0 : 0), UI.yellow, 1);
  }
}

// steam puffs off the head once the body boils
function steam(ctx, t, mech) {
  if (t < 27.6 || t >= 31.2) return;
  const h = mech.project('headTop'); if (!h || h.z > 1) return;
  for (let i = 0; i < 10; i++) {
    const ph = ((t * 0.9 + i * 0.137) % 1), x = h.x + Math.round(Math.sin(i * 2.1 + t * 3) * (4 + ph * 10)), y = h.y - Math.round(ph * 60);
    const r = 2 + Math.round(ph * 4);
    for (let yy = -r; yy <= r; yy++) for (let xx = -r; xx <= r; xx++) if (xx * xx + yy * yy <= r * r && bayer(x + xx, y + yy) < 0.7 * (1 - ph)) rect(ctx, x + xx, y + yy, 1, 1, RAMPS.bone[3]);
  }
}

// guided steps: numbered caption at the bottom + pulsing ring on the part being explained
const PX = 6, PY = 400, PW = 296, PH = 82;
const stepAt = (T, t) => (T.STEPS || []).find(S => t >= S.t0 && t < S.t1 + 0.12);
function caption(ctx, t, T) {
  const S = stepAt(T, t); if (!S) return;
  const intro = cl((t - S.t0) / 0.12), first = !(T.STEPS || []).some(o => o !== S && Math.abs(o.t1 - S.t0) < 0.3 && o.of === S.of);
  const h = first ? Math.round(PH * (0.3 + 0.7 * intro)) : PH, y = PY + Math.round((PH - h) / 2);
  box(ctx, PX, y, PW, h, UI.gold); rect(ctx, PX + 1, y + 1, 30, h - 2, UI.bg3);
  if (h < PH) return;
  // step number badge + progress dots
  for (let r = -11; r <= 11; r++) for (let c = -11; c <= 11; c++) if (r * r + c * c <= 121) rect(ctx, PX + 16 + c, PY + 22 + r, 1, 1, r * r + c * c > 90 ? UI.redD : UI.red);
  text(ctx, String(S.n), PX + 16 - 5, PY + 15, UI.cream, 2, true);
  for (let i = 0; i < S.of; i++) rect(ctx, PX + 10 + (i % 3) * 7, PY + 42 + Math.floor(i / 3) * 7, 5, 5, i < S.n ? UI.yellow : UI.bg2);
  // text types in quickly (0.3 story s), line by line
  const all = S.lines.join(''), shown = Math.floor(all.length * cl((t - S.t0) / 0.3));
  let k = 0;
  S.lines.forEach((ln, i) => { const n = Math.max(0, Math.min(ln.length, shown - k)); k += ln.length; text(ctx, ln.slice(0, n), PX + 38, PY + 8 + i * 24, i === S.lines.length - 1 ? UI.yellow : UI.cream, 2, i === S.lines.length - 1); });
}
export function drawStepRing(ctx, t, T, mech) {
  const S = stepAt(T, t); if (!S || !S.anchor || t > S.t1) return;
  const p = mech.project(S.anchor); if (p.z > 1) return;
  const u = cl((t - S.t0) / 0.25), R = Math.round(26 - 12 * u + 2 * Math.sin(t * 9));
  for (let k = 0; k < 96; k++) { const a = k / 96 * Math.PI * 2; for (const dr of [0, 1, 2]) { const x = Math.round(p.x + Math.cos(a) * (R + dr)), y = Math.round(p.y + Math.sin(a) * (R + dr)); if (dr < 2 || bayer(x, y) < 0.5) rect(ctx, x, y, 1, 1, dr === 1 ? RAMPS.gold[4] : RAMPS.ink[0]); } }
}

export function fxBoxes(t, T) {
  const b = [];
  if (stepAt(T, t)) b.push({ x: PX - 2, y: PY - 4, w: PW + 4, h: PH + 6 });
  if (t >= 5.0 && t < 7.3) b.push({ x: 188, y: 324, w: 116, h: 100 });
  if (t >= 25.0 && t < 31.0) b.push({ x: 250, y: 296, w: 54, h: 196 });
  return b;
}
export function drawOverlay(ctx, t, mech, T) { caption(ctx, t, T); crates(ctx, t); thermo(ctx, t); steam(ctx, t, mech); }
