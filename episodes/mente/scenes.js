// "E se você pudesse ler mentes?" v2 — every beat explains its number with something you can picture.
// Each scene draws the world on the low-res canvas (L, 180x320) and pushes full-res overlays into ov (low-res coords, x2 later).
import { C, RAMPS, bayer } from '../../common/palette.js';
import { LW, LH, FLOOR, cl, sm, R, disc, ring, line, rng, LOOKS, POSE, person, nightSky, city, streetFloor, lamp, car, globe, brainIcon, mriIcon, apple, shops, compass, everest, padlock, monitor, brainSlice } from './art.js';

export const B = {
  hook: [0, 6.2], ask: [6.2, 9.2], signal: [9.2, 15.6], force: [15.6, 25.2], dist: [25.2, 35.6],
  bridge: [35.6, 38.0], scan: [38.0, 41.6], train: [41.6, 45.4], gist: [45.4, 50.4], other: [50.4, 53.4], resist: [53.4, 56.6],
  implant: [56.6, 60.2], inner: [60.2, 65.2], pass: [65.2, 70.2], ways: [70.2, 76.8], bill: [76.8, 82.4], watt: [82.4, 87.0], loop: [87.0, 89.7],
};
export const DURATION = 89.7;
const HEAD = 46;   // feet -> top of head (sprites are 1.5x)

// ---------- the street and its walkers ----------
const WALK = [
  { look: 'ana', x0: 0, v: 11, th: 'ESQUECI O GÁS?' },
  { look: 'beto', x0: 150, v: -9, th: 'TÔ ATRASADO!' },
  { look: 'dona', x0: 70, v: 6, th: 'QUE FOME...' },
  { look: 'cara', x0: 205, v: -12, th: 'BOLETO VENCE HOJE' },
  { look: 'moca', x0: 115, v: 8, th: 'SERÁ QUE ELE ME VIU?' },
];
const EXTRA = ['WI-FI CAIU?', 'PIZZA', 'SONO...', 'ODEIO SEGUNDA', 'LÁ LÁ LÁ', 'VAI CHOVER?', 'CADÊ MEU FONE', 'PAGUEI A LUZ?', 'MEU GATO', 'QUE HORAS SÃO', 'FÉRIAS JÁ', 'ELE TÁ OLHANDO?'];
const wx = (w, u) => ((w.x0 + w.v * u) % 240 + 240) % 240 - 30;
function street(L, t, dim = 0) { nightSky(L, 0, t); city(L, 0, dim); shops(L, t); lamp(L, 58, 1, t); lamp(L, 118, 1, t); streetFloor(L, 0); }
export function bubble(ov, x, y, text, o = {}) { ov.push({ k: 'bubble', x, y, text, ...o }); }
export function label(ov, x, y, text, col, sc = 1, o = {}) { ov.push({ k: 'label', x, y, text, col, sc, ...o }); }
const scramble = (s, t) => s.split('').map((ch, i) => ch === ' ' ? ' ' : '#@%&?!*'[(i * 7 + Math.floor(t * 20)) % 7]).join('');

function hook(L, ov, t, u, opts = {}) {
  street(L, t);
  ov.push({ k: 'shopSigns' });
  const noise = cl((u - 4.3) / 0.4), heads = [];
  WALK.forEach((w, i) => { if (opts.only && opts.only !== w.look) return; const st = opts.stop?.[w.look], x = st ?? wx(w, u);
    const flip = opts.face?.[w.look] ? opts.face[w.look] === 'left' : w.v < 0;
    person(L, x, FLOOR + (i % 2) * 6, LOOKS[w.look], st == null ? POSE.walk(x * 0.3) : POSE.idle(t), { t }, flip);
    heads.push([x, FLOOR + (i % 2) * 6 - HEAD, w, i]); });
  const dizzy = noise > 0;
  person(L, opts.heroX ?? 90, FLOOR + 14, LOOKS.hero, dizzy ? POSE.holdHead(t) : POSE.idle(t), { eyes: dizzy ? 'dizzy' : 'normal', hairUp: noise > 0.5, mouth: dizzy ? 'o' : 'none', t }, !!opts.heroFlip);
  if (opts.noBubbles) return heads;
  heads.forEach(([x, y, w, i]) => { const tb = 0.5 + i * 0.45; if (u >= tb) bubble(ov, x, y - 2 - (i % 2) * 12, noise > 0 ? scramble(w.th, t) : w.th, { pop: u - tb, jit: noise * 2, noise }); });
  if (u > 2.6) { const r = rng(7), n = Math.min(EXTRA.length, Math.floor((u - 2.6) * 6)); for (let k = 0; k < n; k++) { const [x, y] = heads[Math.floor(r() * heads.length)] || [90, 180];
    bubble(ov, x + (r() - 0.5) * 34, y - 24 - (k % 4) * 14 - r() * 6, noise > 0 ? scramble(EXTRA[k], t + k) : EXTRA[k], { pop: u - 2.6 - k / 6, jit: noise * 2, noise }); } }
  if (noise > 0) for (let k = 0; k < 220 * noise; k++) { const r = rng(Math.floor(t * 30) * 977 + k); R(L, r() * LW, 60 + r() * 170, 1 + (r() > 0.8), 1, r() > 0.5 ? RAMPS.lav[1] : C.white); }
  return heads;
}

// ---------- the head, inside ----------
function bigHead(L, t, u, cx, cy, r) {
  disc(L, cx, cy, r + 1, C.ink); disc(L, cx, cy, r, RAMPS.skin[3]);
  for (let a = Math.PI * 0.75; a < Math.PI * 1.95; a += 0.01) for (let k = 0; k < 6; k++) R(L, cx + Math.cos(a) * (r - k), cy + Math.sin(a) * (r - k), 1, 1, k < 1 ? RAMPS.hair[2] : RAMPS.hair[3]);
  R(L, cx + r - 2, cy + 2, 6, 6, RAMPS.skin[3]); R(L, cx + r + 3, cy + 2, 1, 6, C.ink);
  disc(L, cx + r - 10, cy - 4, 4, C.white); disc(L, cx + r - 9, cy - 3, 2, RAMPS.teal[2]); R(L, cx + r - 8, cy - 4, 1, 1, C.ink);
  disc(L, cx - 6, cy + 6, 5, RAMPS.skin[2]);
  const bx = cx - 4, by = cy - 10, rx = Math.round(r * 0.62), ry = Math.round(r * 0.46);
  for (let y = -ry; y <= ry; y++) for (let x = -rx; x <= rx; x++) if ((x * x) / (rx * rx) + (y * y) / (ry * ry) <= 1) R(L, bx + x, by + y, 1, 1, (Math.sin(x * 0.7 + Math.cos(y * 0.5) * 2) > 0.75 || Math.cos(y * 0.9 + x * 0.2) > 0.9) ? RAMPS.red[2] : RAMPS.red[3]);
  ring(L, bx, by, rx + 1, ry + 1, RAMPS.red[1], 0.02);
  const r0 = rng(3), N = [];
  for (let i = 0; i < 26; i++) { let x, y; do { x = (r0() * 2 - 1) * (rx - 3); y = (r0() * 2 - 1) * (ry - 3); } while ((x * x) / (rx * rx) + (y * y) / (ry * ry) > 0.8); N.push([bx + Math.round(x), by + Math.round(y)]); }
  N.forEach(([x, y], i) => { const nb = N[(i * 7 + 3) % N.length]; const ph = ((u * 1.6 - (x - bx + rx) / (2 * rx)) % 1 + 1) % 1, on = ph < 0.12;
    if (on) line(L, x, y, nb[0], nb[1], RAMPS.gold[3]); R(L, x - 1, y - 1, 3, 3, on ? RAMPS.gold[4] : RAMPS.red[1]); });
  return [bx, by, rx, ry];
}
function fieldLines(L, cx, cy, u, amp = 1) {
  if (amp < 0.02) return;
  for (let k = 0; k < 4; k++) { const grow = ((u * 0.6 + k / 4) % 1), rx = 50 + grow * 40, ry = 42 + grow * 34, col = grow < 0.5 ? RAMPS.teal[3] : RAMPS.teal[1];
    for (let a = 0; a < 6.283; a += 0.04) { if (Math.floor(a * 8 + u * 6) % 2) continue; R(L, cx + Math.cos(a) * rx * amp, cy + Math.sin(a) * ry * amp, 1, 1, col); } }
}
function labRoom(L, t) {
  R(L, 0, 0, LW, LH, RAMPS.ink[1]); for (let y = 30; y < FLOOR; y += 20) for (let x = (y / 20 % 2) * 10; x < LW; x += 20) R(L, x, y, 19, 19, RAMPS.ink[2]);
  R(L, 0, FLOOR, LW, LH - FLOOR, RAMPS.metal[1]); for (let x = 0; x < LW; x += 16) R(L, x, FLOOR, 1, LH - FLOOR, RAMPS.metal[0]); R(L, 0, FLOOR, LW, 2, RAMPS.metal[2]);
}

// ---------- scenes ----------
export function drawScene(L, ov, t) {
  const S = Object.entries(B).find(([, [a, b]]) => t >= a && t < b)?.[0] || 'loop', u = t - B[S][0];
  ov.scene = S; ov.u = u;
  if (S === 'hook') hook(L, ov, t, u);

  if (S === 'ask') {
    if (u < 0.4) { hook(L, ov, t, 4.6 - u * 10); ov.vhs = 1; }
    else { hook(L, ov, t, 0, { stop: { dona: 66 }, only: 'dona', heroX: 128, heroFlip: true, noBubbles: true }); bubble(ov, 66, FLOOR - HEAD - 2, 'QUE FOME...', { pop: u - 0.5 });
      ov.zoom = { x: 68, y: FLOOR - 34, k: 1 + 5 * sm((u - 1.7) / 1.3) }; }
  }

  if (S === 'signal') {
    R(L, 0, 0, LW, LH, C.ink); for (let y = 4; y < LH; y += 8) for (let x = 4; x < LW; x += 8) R(L, x, y, 1, 1, RAMPS.ink[2]);
    const [bx, by] = bigHead(L, t, u, 92, 168, 46); if (u > 2.4) fieldLines(L, 92, 162, u - 2.4, sm((u - 2.4) / 0.6));
    if (u > 0.4 && u < 2.5) label(ov, bx + 20, by - 42, 'NEURÔNIOS', RAMPS.gold[3], 1, { arrow: [bx + 6, by - 6] });
    if (u > 3.0) label(ov, 92, 236, 'CAMPO MAGNÉTICO', RAMPS.teal[3], 1, { center: true });
  }

  if (S === 'force') {
    if (u < 4.0) { // a compass: the Earth's field swings it, the brain's does nothing
      street(L, t, 0.3);
      const near = sm((u - 2.0) / 0.6), head = u > 2.0;
      person(L, 54, FLOOR + 8, LOOKS.dona, POSE.idle(t), { t });
      const hx = 110 - near * 30; person(L, hx + 14, FLOOR + 12, LOOKS.hero, POSE.hold(t), { eyes: head && u > 3.0 ? 'squint' : 'wide', t }, true);
      const ang = head ? 0.02 * Math.sin(t * 2) : (1 - sm(u / 1.2)) * 2.6 + Math.sin(u * 9) * 0.25 * Math.max(0, 1 - u);
      compass(L, hx - 4, FLOOR - 26, 13, ang, t);
      if (u > 3.0) bubble(ov, hx + 14, FLOOR - 40, 'NADA...', { pop: u - 3.0 });
    } else { // if the Earth's field were Everest, the brain's would be a sheet of paper
      const v = u - 4.0, rise = sm(v / 1.0);
      R(L, 0, 0, LW, LH, RAMPS.ink[1]); for (let y = 0; y < 150; y++) for (let x = (y & 1); x < LW; x += 2) if (bayer(x, y) < (1 - y / 150) * 0.3) R(L, x, y, 1, 1, RAMPS.ink[0]);
      const r = rng(4); for (let i = 0; i < 40; i++) R(L, r() * LW, r() * 120, 1, 1, i % 4 ? RAMPS.lav[0] : C.white);
      const top = Math.round(FLOOR - (FLOOR - 60) * rise); everest(L, 74, top, FLOOR, t);
      R(L, 0, FLOOR, LW, LH - FLOOR, RAMPS.ink[2]);
      // height bar on the right
      R(L, 160, top, 3, FLOOR - top, RAMPS.teal[3]); R(L, 156, top, 11, 1, RAMPS.teal[4]); R(L, 156, FLOOR - 1, 11, 1, RAMPS.teal[4]);
      if (v > 1.0) { label(ov, 178, top - 2, 'TERRA', RAMPS.teal[3], 1, { right: true }); label(ov, 178, top + 6, '8.849 M', RAMPS.teal[3], 1, { right: true }); }
      // the hero at the foot holding a sheet of paper, and a magnified inset
      person(L, 150, FLOOR + 10, LOOKS.hero, POSE.hold(t), { eyes: 'wide', t }, true);
      R(L, 132, FLOOR - 22, 8, 1, C.white);
      if (v > 2.0) { const k = sm((v - 2.0) / 0.5); const cx = 120, cy = FLOOR - 70, rr = Math.round(26 * k);
        disc(L, cx, cy, rr + 2, C.ink); disc(L, cx, cy, rr, RAMPS.ink[3]); if (k > 0.8) { R(L, cx - 20, cy - 1, 40, 2, C.white); R(L, cx - 20, cy + 1, 40, 1, RAMPS.bone[1]); }
        line(L, cx + rr * 0.5, cy + rr * 0.85, 135, FLOOR - 22, RAMPS.metal[3]);
        if (k > 0.8) { label(ov, cx, cy + 8, 'CÉREBRO', RAMPS.red[3], 1, { center: true }); label(ov, cx, cy + 16, '0,09 MM', RAMPS.red[3], 1, { center: true }); } }
    }
  }

  if (S === 'dist') {
    street(L, t, 0.4);
    // the hero steps back: 4 cm, 8 cm, 12 cm ... 1 m (not to scale); the signal falls with the CUBE of the distance
    const stops = [[0, 1], [1.4, 2], [2.8, 3], [4.6, 25]];
    let mult = 1; for (const [a, m] of stops) if (u >= a) mult = m;
    const kWalk = u < 4.6 ? 0 : sm((u - 4.6) / 1.3);
    const near = [44, 58, 72][Math.min(2, stops.filter(([a]) => u >= a).length - 1)];
    const heroX = u < 4.6 ? near : 72 + kWalk * 86, level = 1 / Math.pow(u < 4.6 ? mult : 1 + 24 * kWalk, 3);
    const noise = sm((u - 6.6) / 1.0);
    person(L, 26, FLOOR + 8, LOOKS.dona, POSE.idle(t), { t });
    fieldLines(L, 27, FLOOR - 30, u, 0.42);
    if (u > 6.6) { car(L, -50 + (u - 6.6) * 70, RAMPS.red[2], t); person(L, 128, FLOOR + 8, LOOKS.cara, POSE.hold(t), { phone: Math.floor(t * 8) % 2 + 1, t }, true);
      for (let k = 0; k < 6; k++) { const r = rng(Math.floor(t * 20) + k); R(L, 118 + (r() - 0.5) * 10, FLOOR - 52 + (r() - 0.5) * 8, 1, 1, r() > 0.5 ? C.white : RAMPS.gold[4]); }
      for (let k = 0; k < 7; k++) { const y = 120 + k * 15, r = rng(k * 13 + Math.floor(t * 10)); let px = 0, py = y; for (let x = 0; x < LW; x += 3) { const ny = y + (r() - 0.5) * 8 * noise; if (bayer(x & 63, k) < noise) line(L, px, py, x, ny, k % 2 ? RAMPS.red[2] : RAMPS.lav[1]); px = x; py = ny; } } }
    person(L, heroX, FLOOR + 14, LOOKS.hero, kWalk > 0 && kWalk < 1 ? POSE.back(heroX * 0.4) : POSE.idle(t), { antenna: noise > 0.3 ? (Math.floor(t * 10) % 2) : level, eyes: noise > 0.4 ? 'dizzy' : 'normal', hairUp: noise > 0.6, t }, true);
    ov.push({ k: 'meter', level, noise, pct: level });
    if (u < 4.6) { const lbl = ['4 CM', '8 CM', '12 CM'][Math.min(2, stops.filter(([a]) => u >= a).length - 1)]; label(ov, (26 + heroX) / 2 + 2, FLOOR - 58, lbl, C.white, 1, { center: true }); }
    else if (u > 5.9 && u < 6.6) label(ov, 100, FLOOR - 58, '1 M', C.white, 1, { center: true });
    if (u > 7.0) label(ov, 62, 210, 'BZZZT!', RAMPS.red[3], 2, { shake: 1 });
  }

  // ---------- second half v3: one idea per beat ----------
  const typ = (s, u, at, cps = 18) => s.slice(0, Math.max(0, Math.floor((u - at) * cps)));
  const scanner = (L, who, eyes) => { R(L, 14, FLOOR - 16, 150, 6, RAMPS.bone[1]); R(L, 24, FLOOR - 10, 4, 10, RAMPS.metal[2]); R(L, 150, FLOOR - 10, 4, 10, RAMPS.metal[2]);
    disc(L, 120, FLOOR - 44, 42, RAMPS.metal[3]); disc(L, 120, FLOOR - 44, 41, RAMPS.bone[2]); disc(L, 120, FLOOR - 40, 18, RAMPS.ink[2]); R(L, 100, FLOOR - 44, 42, 3, RAMPS.teal[3]);
    ov.lying = { x: 104, y: FLOOR - 16, look: who, eyes }; };
  const lab = () => { labRoom(L, t); R(L, 166, FLOOR - 14, 8, 14, RAMPS.hair[2]); disc(L, 170, FLOOR - 20, 6, RAMPS.green[1]); disc(L, 167, FLOOR - 24, 4, RAMPS.green[2], 0.5); };
  const hospital = () => { labRoom(L, t); R(L, 0, 30, LW, 4, RAMPS.teal[1]);
    R(L, 20, FLOOR - 22, 92, 8, RAMPS.bone[2]); R(L, 20, FLOOR - 14, 92, 3, RAMPS.metal[2]); R(L, 24, FLOOR - 11, 3, 11, RAMPS.metal[2]); R(L, 104, FLOOR - 11, 3, 11, RAMPS.metal[2]); R(L, 18, FLOOR - 38, 6, 24, RAMPS.metal[3]); };
  const cable = (x1, y1) => { for (let i = 0; i <= 30; i++) { const s = i / 30, x = 30 + (x1 - 30) * s, y = FLOOR - 40 + (y1 - (FLOOR - 40)) * s - Math.sin(s * Math.PI) * 16; R(L, x, y, 2, 2, RAMPS.metal[1]); } };
  const bigLock = (x, y, open) => { R(L, x - 13, y, 26, 20, RAMPS.gold[2]); R(L, x - 13, y + 16, 26, 4, RAMPS.gold[1]); R(L, x - 2, y + 6, 4, 8, C.ink);
    const sh = open ? -8 : 0, up = open ? 6 : 0; R(L, x - 9 + sh, y - 12 - up, 4, 12 + up, RAMPS.metal[3]); R(L, x + 5 + sh, y - 12 - up, 4, 12 + up, RAMPS.metal[3]); R(L, x - 9 + sh, y - 16 - up, 18, 4, RAMPS.metal[3]); };
  const SX = 10, SY = 96, SWd = 160, SHt = 58;   // the big screen on the wall (low-res)

  if (S === 'bridge') {
    lab(); scanner(L, 'beto', 'normal');
    person(L, 34, FLOOR + 8, LOOKS.hero, POSE.point(t), { eyes: 'wide', t });
    if (u > 0.9) bubble(ov, 34, FLOOR - HEAD + 6, 'E DE PERTO?', { pop: u - 0.9, sc: 2 });
  }

  if (S === 'scan') {
    lab(); scanner(L, 'beto', 'normal'); monitor(L, SX, SY, SWd, SHt);
    // a brain map: the busy areas light up because more blood flows there
    const bx = 90, by = SY + 26; disc(L, bx, by, 20, RAMPS.metal[1]); ring(L, bx, by, 20, 20, RAMPS.metal[2], 0.03);
    for (let k = 0; k < 4; k++) line(L, bx - 14 + k * 9, by - 16, bx - 12 + k * 9, by + 16, RAMPS.metal[0]);
    [[-9, -6, 0.6], [7, 3, 1.4], [-2, 10, 2.2]].forEach(([dx, dy, at]) => { if (u > at) { const p = 0.6 + 0.4 * Math.sin(t * 6 + dx); disc(L, bx + dx, by + dy, Math.round(4 + p * 2), RAMPS.red[2]); disc(L, bx + dx, by + dy, 3, RAMPS.gold[3]); } });
    if (u > 0.6) { label(ov, 16, SY + 8, 'ÁREA', RAMPS.lav[2], 1); label(ov, 16, SY + 16, 'ACESA =', RAMPS.lav[2], 1); label(ov, 16, SY + 24, 'MAIS', RAMPS.red[3], 1); label(ov, 16, SY + 32, 'SANGUE', RAMPS.red[3], 1); }
    person(L, 34, FLOOR + 8, LOOKS.hero, POSE.point(t), { t });
  }

  if (S === 'train') {
    lab(); scanner(L, 'beto', 'normal'); monitor(L, SX, SY, SWd, SHt);
    // little speaker playing stories into his ears
    R(L, 150, FLOOR - 34, 10, 12, RAMPS.ink[3]); disc(L, 155, FLOOR - 29, 3, RAMPS.metal[3]);
    for (let k = 0; k < 3; k++) { const a = ((u * 0.8 + k / 3) % 1); label(ov, 146 - a * 20, FLOOR - 40 - a * 20, k % 2 ? 'BLÁ' : 'BLÁ BLÁ', RAMPS.lav[2], 1); }
    const h = Math.min(16, Math.floor(u / 3.0 * 16));
    disc(L, 30, SY + 27, 15, C.ink); disc(L, 30, SY + 27, 13, RAMPS.bone[2]); const ang = u * 9; line(L, 30, SY + 27, 30 + Math.sin(ang) * 10, SY + 27 - Math.cos(ang) * 10, C.ink);
    ov.push({ k: 'hours', h, x: 50, y: SY + 20 });
    // the decoder fills in Beto's pattern square by square
    const n = Math.floor(30 * cl(u / 3.0)), r0 = rng(29);
    for (let i = 0; i < 30; i++) { const on = r0() < 0.5; if (i >= n) continue; R(L, 104 + (i % 6) * 9, SY + 8 + Math.floor(i / 6) * 8, 8, 7, on ? RAMPS.gold[3] : RAMPS.ink[3]); }
    label(ov, 104, SY + 50, 'PADRÃO DO BETO', RAMPS.gold[3], 1);
  }

  if (S === 'gist') {
    lab(); scanner(L, 'beto', 'normal'); monitor(L, SX, SY, SWd, SHt);
    person(L, 34, FLOOR + 8, LOOKS.hero, POSE.idle(t), { mouth: u < 1.8 ? 'o' : 'none', t });
    if (u > 0.2 && u < 2.0) bubble(ov, 34, FLOOR - HEAD + 6, 'AINDA NÃO TENHO CARTEIRA', { pop: u - 0.2 });
    label(ov, 15, SY + 5, typ('ELE OUVIU:', u, 0.3, 30), RAMPS.lav[2], 1);
    label(ov, 15, SY + 13, typ('AINDA NÃO TENHO CARTEIRA', u, 0.4, 30), C.white, 1);
    if (u > 1.7) label(ov, 15, SY + 25, 'A MÁQUINA ESCREVEU:', RAMPS.lav[2], 1);
    label(ov, 15, SY + 33, typ('ELA NEM COMEÇOU', u, 1.9, 14), RAMPS.green[2], 2);
    label(ov, 15, SY + 44, typ('A APRENDER A DIRIGIR', u, 2.9, 14), RAMPS.green[2], 2);
  }

  if (S === 'other') {
    lab(); scanner(L, 'ana', u > 1.0 ? 'squint' : 'normal'); monitor(L, SX, SY, SWd, SHt);
    person(L, 34, FLOOR + 8, LOOKS.beto, POSE.idle(t), { eyes: u > 1.0 ? 'wide' : 'normal', mouth: u > 1.0 ? 'o' : 'none', t });
    label(ov, 15, SY + 5, 'DECODIFICADOR: BETO', RAMPS.gold[3], 1); label(ov, 15, SY + 13, 'NO SCANNER: ANA', RAMPS.lav[2], 1);
    if (u > 0.7) ov.push({ k: 'screen', x: SX + 2, y: SY + 22, text: '', garbage: true });
  }

  if (S === 'resist') {
    lab(); scanner(L, 'beto', 'squint'); monitor(L, SX, SY, SWd, SHt);
    if (u > 0.5) bubble(ov, 74, FLOOR - 30, '7 X 8 = 56...', { pop: u - 0.5, sc: 2 });
    label(ov, 15, SY + 5, 'A MÁQUINA ESCREVEU:', RAMPS.lav[2], 1);
    if (u > 1.0) { if (u < 1.5) ov.push({ k: 'screen', x: SX + 2, y: SY + 14, text: '', garbage: true }); else label(ov, 80, SY + 20, '???', RAMPS.red[3], 3, { center: true }); }
  }

  if (S === 'implant') {
    hospital(); ov.lying = { x: 30, y: FLOOR - 22, look: 'paciente', eyes: 'normal', implant: 1, headLeft: true };
    // inset: the head from the side, sensors over the area that moves the mouth
    const k = sm((u - 0.3) / 0.4), cx = 104, cy = 138, rr = Math.round(40 * k);
    if (k > 0) { disc(L, cx, cy, rr + 2, C.ink); disc(L, cx, cy, rr, RAMPS.ink[2]);
      if (k > 0.95) { const [bx, by, rx] = bigHead(L, t, u, cx - 4, cy + 8, 30); const chx = bx + Math.round(rx * 0.35), chy = by + 4, on = Math.floor(t * 4) % 2;
        R(L, chx - 5, chy - 4, 10, 8, C.ink); R(L, chx - 4, chy - 3, 8, 6, on ? RAMPS.gold[4] : RAMPS.gold[2]); for (let i = 0; i < 3; i++) R(L, chx - 3 + i * 3, chy - 1, 1, 1, C.ink);
        line(L, chx, chy - 4, chx - 20, cy - 34, RAMPS.metal[3]);
        if (u > 1.0) label(ov, chx - 24, cy - 44, 'SENSORES', RAMPS.gold[3], 1, { center: true }); }
      line(L, cx - rr * 0.7, cy + rr * 0.7, 40, FLOOR - 30, RAMPS.metal[3]); }
  }

  if (S === 'inner') {
    hospital(); ov.lying = { x: 30, y: FLOOR - 22, look: 'paciente', eyes: u > 0.3 && u < 2.0 ? 'closed' : 'normal', implant: 1, headLeft: true };
    monitor(L, SX, SY, SWd, SHt); cable(90, SY + SHt + 6);
    if (u > 0.3 && u < 2.4) bubble(ov, 58, FLOOR - 34, 'EU QUERO BEBER ÁGUA', { pop: u - 0.3 });
    label(ov, 15, SY + 5, 'A MÁQUINA ESCREVEU:', RAMPS.lav[2], 1);
    const words = [['EU', 1], ['QUERO', 1], ['BEBER', 1], ['ÁGUIA', 0]];
    words.forEach(([w, ok], i) => { const at = 0.9 + i * 0.4; if (u < at) return; const x = 16 + (i % 2) * 76, y = SY + 15 + Math.floor(i / 2) * 18;
      R(L, x, y, 70, 15, ok ? RAMPS.green[1] : RAMPS.red[1]); R(L, x + 1, y + 1, 68, 13, C.ink);
      label(ov, x + 4, y + 4, w, ok ? RAMPS.green[2] : RAMPS.red[3], 2);
      if (u > at + 0.3) { if (ok) { line(L, x + 58, y + 8, x + 61, y + 11, RAMPS.green[2]); line(L, x + 61, y + 11, x + 66, y + 4, RAMPS.green[2]); } else { line(L, x + 58, y + 4, x + 65, y + 11, RAMPS.red[3]); line(L, x + 65, y + 4, x + 58, y + 11, RAMPS.red[3]); } } });
    if (u > 2.9) label(ov, 90, SY + 66, '3 DE 4 CERTAS', RAMPS.gold[3], 2, { center: true });
  }

  if (S === 'pass') {
    hospital(); const sol = u > 2.2, open = u > 3.6;
    ov.lying = { x: 30, y: FLOOR - 22, look: 'paciente', eyes: !sol && u > 1.2 ? 'wide' : sol && u < 3.6 ? 'closed' : 'normal', implant: 1, headLeft: true };
    monitor(L, SX, SY, SWd, SHt); cable(90, SY + SHt + 6);
    if (!sol) { label(ov, 15, SY + 5, 'A MÁQUINA ESCREVEU:', RAMPS.lav[2], 1); label(ov, 15, SY + 18, typ('ESSE MÉDICO', u, 0.3, 12), RAMPS.red[3], 2); label(ov, 15, SY + 32, typ('É CHATO...', u, 1.3, 12), RAMPS.red[3], 2);
      if (u > 1.2) label(ov, 58, FLOOR - 52, '!', RAMPS.red[3], 3, { shake: 1 }); }
    else { bigLock(90, SY + 26, open); label(ov, 15, SY + 5, open ? 'LIGADO' : 'DESLIGADO', open ? RAMPS.green[2] : RAMPS.metal[3], 1);
      if (u > 2.5 && u < 4.4) bubble(ov, 58, FLOOR - 34, 'CHITTY CHITTY', { pop: u - 2.5, line2: 'BANG BANG' }); }
  }

  if (S === 'ways') {
    R(L, 0, 0, LW, LH, C.ink); for (let y = 0; y < LH; y++) for (let x = (y & 1); x < LW; x += 2) if (bayer(x, y) < y / LH * 0.25) R(L, x, y, 1, 1, RAMPS.lav[0]);
    const cards = [['DE LONGE (TELEPATIA)', 'IMPOSSÍVEL', 'SINAL FRACO DEMAIS + RUÍDO', RAMPS.red], ['RESSONÂNCIA', 'SÓ A IDEIA', '16 H DE TREINO E SE ELE QUISER', RAMPS.gold], ['IMPLANTE', 'JÁ FUNCIONA', 'PRECISA DE CIRURGIA E SENHA', RAMPS.green]];
    cards.forEach(([name, verdict, sub, col], i) => { const at = 0.3 + i * 1.9; if (u < at) return; const y = 74 + i * 58, p = u - at < 0.08 ? 1 : 0;
      R(L, 6, y - p, 168, 50, col[1]); R(L, 7, y + 1 - p, 166, 48, RAMPS.ink[1]);
      const ix = 24, iy = y + 24;
      if (i === 0) { brainIcon(L, ix, iy, 8); for (let k = 0; k < 3; k++) ring(L, ix, iy, 11 + k * 3, 11 + k * 3, RAMPS.lav[1], 0.12, -0.6, 0.6); line(L, ix - 12, iy - 12, ix + 12, iy + 12, RAMPS.red[3]); line(L, ix + 12, iy - 12, ix - 12, iy + 12, RAMPS.red[3]); }
      if (i === 1) mriIcon(L, ix, iy, 10);
      if (i === 2) { brainIcon(L, ix, iy, 9); R(L, ix - 3, iy - 8, 7, 5, RAMPS.gold[3]); R(L, ix - 2, iy - 7, 5, 3, RAMPS.gold[4]); }
      label(ov, 46, y + 6, name, C.white, 2); label(ov, 46, y + 19, verdict, col === RAMPS.green ? RAMPS.green[2] : col[3], 3); label(ov, 46, y + 38, sub, RAMPS.lav[2], 1); });
    person(L, 150, 300, LOOKS.hero, POSE.idle(t), { eyes: u > 4.4 ? 'wide' : 'normal', t }, true);
  }

  if (S === 'bill') {
    street(L, t, 0.2);
    const cx = 6, cy = 110; R(L, cx, cy, 168, 62, RAMPS.metal[3]); R(L, cx, cy, 168, 3, RAMPS.metal[4]); R(L, cx, cy + 48, 168, 3, RAMPS.red[2]); R(L, cx - 1, cy - 1, 170, 1, C.ink);
    const r = rng(9);
    for (let w = 0; w < 5; w++) { const x = cx + 6 + w * 33; R(L, x, cy + 8, 26, 30, RAMPS.blue[0]);
      for (let k = 0; k < 9; k++) { const hx = x + 3 + (k % 3) * 8 + (r() - 0.5) * 2, hy = cy + 14 + Math.floor(k / 3) * 9 + Math.round(Math.sin(t * 3 + k + w) * 0.6); disc(L, hx, hy, 3, [RAMPS.skin[1], RAMPS.skin[2], RAMPS.skin[3], RAMPS.skin[4]][Math.floor(r() * 4)]); R(L, hx - 3, hy - 3, 7, 2, [RAMPS.hair[0], RAMPS.hair[3], RAMPS.gold[3], RAMPS.metal[3]][Math.floor(r() * 4)]); } }
    for (const x of [cx + 20, cx + 140]) { disc(L, x, cy + 62, 6, C.ink); disc(L, x, cy + 62, 3, RAMPS.metal[2]); }
    person(L, 146, FLOOR + 14, LOOKS.hero, POSE.hold(t), { clip: 1, eyes: u > 4.6 ? 'wide' : 'normal', mouth: u > 4.6 ? 'o' : 'none', t }, true);
    if (u > 4.6) for (let k = 0; k < 3; k++) { const a = ((u * 1.5 + k / 3) % 1); R(L, 134 + k * 3, FLOOR - 40 + a * 8, 1, 2, RAMPS.teal[3]); }
    ov.push({ k: 'bill', u });
  }

  if (S === 'watt') {
    R(L, 0, 0, LW, LH, C.ink); for (let y = 0; y < LH; y++) for (let x = (y & 1); x < LW; x += 2) if (bayer(x, y) < y / LH * 0.3) R(L, x, y, 1, 1, RAMPS.red[0]);
    const x = 64, y = 70, squint = u > 0.4;
    R(L, x - 1, y - 1, 54, 62, C.ink); R(L, x, y, 52, 60, RAMPS.bone[2]); R(L, x, y + 54, 52, 6, RAMPS.bone[1]); R(L, x + 2, y + 2, 48, 2, RAMPS.bone[3]);
    R(L, x + 8, y + 60, 9, 4, C.ink); R(L, x + 35, y + 60, 9, 4, C.ink);
    for (const ex of [x + 15, x + 37]) { if (squint) { R(L, ex - 5, y + 13, 10, 2, C.ink); R(L, ex - 4, y + 10, 8, 1, C.ink); } else { disc(L, ex, y + 13, 5, C.white); R(L, ex, y + 12, 2, 2, C.ink); } }
    const dx = x + 26, dy = y + 48; R(L, dx - 18, dy - 18, 36, 19, C.ink);
    for (let a = 0; a <= 1; a += 0.02) { const ang = Math.PI * (1 - a), col = a < 0.45 ? RAMPS.green[1] : a < 0.75 ? RAMPS.gold[2] : RAMPS.red[2]; for (let rr = 13; rr < 16; rr++) R(L, dx + Math.cos(ang) * rr, dy - Math.sin(ang) * rr, 1, 1, col); }
    const ang = Math.PI * (1 - 0.006 * (Math.sin(t * 40) + 1)); line(L, dx, dy, dx + Math.cos(ang) * 12, dy - Math.sin(ang) * 12, RAMPS.red[3]); R(L, dx - 1, dy - 1, 3, 3, RAMPS.metal[2]);
    if (u > 1.0 && u < 1.8) { const k2 = Math.floor(u * 8) % 2; R(L, dx + 8 + k2, dy - 22 + k2 * 2, 5, 4, RAMPS.bone[1]); }
    if (u > 1.8) { const mx = dx + 4, my = dy - 8; ring(L, mx, my, 9, 9, RAMPS.metal[3], 0.04); ring(L, mx, my, 8, 8, RAMPS.bone[3], 0.06); line(L, mx + 7, my + 7, mx + 14, my + 15, RAMPS.hair[2]); }
    ov.push({ k: 'watt', u });
  }

  if (S === 'loop') {
    const v = t - DURATION, mx = Math.min(150, wx(WALK[4], B.loop[0] + 0.6 - DURATION));
    hook(L, ov, t, v, { stop: u > 0.6 ? { moca: mx } : {}, face: u > 0.6 ? { moca: 'left' } : {}, noBubbles: true });
    if (u > 0.9) bubble(ov, mx, FLOOR - HEAD - 2, 'SERÁ QUE ELE TÁ', { pop: u - 0.9, line2: 'LENDO MINHA MENTE?' });
  }
}
