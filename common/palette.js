// Fixed 48-colour palette, organised as material ramps (dark -> light). Defined once for the series.
export const RAMPS = {
  ink:   ['#0b0a18', '#14112b', '#1f1a3d', '#2d2552'],
  lav:   ['#463a7a', '#8b7fd0', '#c9c0f0'],
  skin:  ['#5a2e22', '#8f4c33', '#c27a55', '#e8a77c', '#ffd3ad'],
  hair:  ['#1a1214', '#3a2620', '#5e3d2e', '#87593f'],
  blue:  ['#13234f', '#1f3f8f', '#2f62d6', '#6fb4ff', '#bfe3ff'],
  gold:  ['#5e3a10', '#a8741c', '#f0b93a', '#ffe14d', '#fff3a8'],
  red:   ['#4a0f1f', '#93303b', '#d93a3a', '#ff8a6b', '#ffd0bd'],
  bone:  ['#6e6248', '#c9b88f', '#f2e6c4', '#fff8e7'],
  teal:  ['#0f3b40', '#1f7f7a', '#2fa898', '#5fe0c8', '#b5fff0'],
  metal: ['#2b2e40', '#3f4359', '#5e6384', '#a3a8c3', '#e6e8f2'],
  green: ['#0d2a1e', '#1d7a46', '#59ff8a'],
};
export const PALETTE_HEX = Object.values(RAMPS).flat();
if (PALETTE_HEX.length !== 48) throw new Error('palette must have 48 colours, has ' + PALETTE_HEX.length);
const toRGB = h => [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)];
export const PALETTE = PALETTE_HEX.map(toRGB);
export const rgb01 = h => toRGB(h).map(v => v / 255);
const key = (r, g, b) => (r << 16) | (g << 8) | b;

// colour -> brighter / darker neighbour inside its ramp
export const BRIGHT = new Map(), DARK = new Map();
for (const r of Object.values(RAMPS)) r.forEach((h, i) => {
  const k = key(...toRGB(h));
  BRIGHT.set(k, key(...toRGB(r[Math.min(i + 1, r.length - 1)])));
  DARK.set(k, key(...toRGB(r[Math.max(i - 1, 0)])));
});

// UI colours (all from the palette)
export const C = {
  ink: RAMPS.ink[0], bg: RAMPS.ink[1], bg2: RAMPS.ink[2], bg3: RAMPS.ink[3],
  pDim: RAMPS.lav[0], p: RAMPS.lav[1], lav: RAMPS.lav[2],
  cream: RAMPS.bone[2], creamS: RAMPS.bone[1], white: RAMPS.bone[3],
  gold: RAMPS.gold[2], goldD: RAMPS.gold[1], yellow: RAMPS.gold[3],
  red: RAMPS.red[2], redD: RAMPS.red[1], coral: RAMPS.red[3],
  teal: RAMPS.teal[3], tealL: RAMPS.teal[4], blueL: RAMPS.blue[3],
  dig: RAMPS.green[2], grn: RAMPS.green[1], grnD: RAMPS.green[0], metal: RAMPS.metal[3],
};
// flow types: colour ramp [dark, mid, light] + legend name
export const FLOW_TYPES = {
  chem:  { name: 'QUÍMICA', c: [RAMPS.green[0], RAMPS.green[1], RAMPS.green[2]] },
  elec:  { name: 'ELÉTRICA', c: [RAMPS.gold[1], RAMPS.gold[3], RAMPS.gold[4]] },
  mech:  { name: 'MECÂNICA', c: [RAMPS.teal[2], RAMPS.teal[3], RAMPS.teal[4]] },
  heat:  { name: 'CALOR', c: [RAMPS.red[1], RAMPS.red[2], RAMPS.red[3]] },
  light: { name: 'LUZ', c: [RAMPS.blue[3], RAMPS.blue[4], RAMPS.bone[3]] },
};

const M2 = (a, b) => (a === 0 ? (b === 0 ? 0 : 3) : (b === 0 ? 2 : 1));
export function bayer(x, y) { return (4 * M2(x & 1, y & 1) + M2((x >> 1) & 1, (y >> 1) & 1) + 0.5) / 16; }

let LUT = null;
function lut() {
  if (LUT) return LUT;
  LUT = new Uint8Array(64 * 64 * 64);
  for (let r = 0; r < 64; r++) for (let g = 0; g < 64; g++) for (let b = 0; b < 64; b++) {
    const R = r * 4 + 2, G = g * 4 + 2, B = b * 4 + 2;
    let best = 0, bd = 1e9;
    PALETTE.forEach((p, i) => { const d = (R - p[0]) ** 2 * 0.3 + (G - p[1]) ** 2 * 0.59 + (B - p[2]) ** 2 * 0.11; if (d < bd) { bd = d; best = i; } });
    LUT[(r << 12) | (g << 6) | b] = best;
  }
  return LUT;
}
export const EXACT = new Set(PALETTE.map(p => key(...p)));
// quantise blended pixels to the palette with 4x4 ordered dithering; exact palette pixels stay
export function quantize(d, w, h, spread = 14) {
  const L = lut();
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
    const i = (y * w + x) * 4;
    if (EXACT.has(key(d[i], d[i + 1], d[i + 2]))) { d[i + 3] = 255; continue; }
    const o = (bayer(x, y) - 0.5) * spread;
    const p = PALETTE[L[((Math.max(0, Math.min(255, d[i] + o)) >> 2) << 12) | ((Math.max(0, Math.min(255, d[i + 1] + o)) >> 2) << 6) | (Math.max(0, Math.min(255, d[i + 2] + o)) >> 2)]];
    d[i] = p[0]; d[i + 1] = p[1]; d[i + 2] = p[2]; d[i + 3] = 255;
  }
}
export { key as rgbKey };
