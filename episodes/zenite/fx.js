// Episode B 2D FX: fiction wave (gold/coral, rings), reality laser, gyroscope torque arc.
import { C, RAMPS, bayer } from '../../common/palette.js';
import { rect, line } from '../../common/hud.js';
import { BEAM_FICTION, BEAM_REAL } from './timeline.js';

function beam(ctx, a, b, w, core, mid, glow, rings = 0, t = 0) {
  const dx = b.x - a.x, dy = b.y - a.y, n = Math.max(Math.abs(dx), Math.abs(dy), 1);
  for (let k = 0; k <= n; k++) {
    const x = Math.round(a.x + dx * k / n), y = Math.round(a.y + dy * k / n);
    const ww = w + (rings && ((k - Math.floor(t * 120)) % 18 + 18) % 18 < 3 ? 2 : 0);
    for (let o = -ww; o <= ww; o++) {
      const yy = y + o, ao = Math.abs(o);
      if (ao >= w) { if (bayer(x, yy) < 0.55) rect(ctx, x, yy, 1, 1, glow); }
      else rect(ctx, x, yy, 1, 1, ao <= w / 3 ? core : mid);
    }
  }
}
export function drawFX(ctx, t, mech) {
  const palm = mech.project('palm');
  if (t < 8.3) {                                    // fiction: the core shines through the chest window
    const c = mech.project('coreFront'), pulse = Math.floor(t * 10) % 3;
    for (let k = 0; k < 3; k++) {
      const r = 4 + k * 4 + pulse, col = [RAMPS.gold[4], RAMPS.gold[3], RAMPS.red[3]][k];
      for (let i = 0; i < 48; i++) { const a = i / 48 * Math.PI * 2 + t * (k % 2 ? -4 : 4); if (i % 4 < 2) rect(ctx, Math.round(c.x + Math.cos(a) * r * 0.5), Math.round(c.y + Math.sin(a) * r), 1, 1, col); }
    }
    rect(ctx, c.x - 1, c.y - 2, 3, 5, RAMPS.gold[4]);
  }
  if (t >= 2.5 && t < BEAM_FICTION[1]) {
    const c = Math.min(1, (t - 2.5) / 1.0), r = Math.round(3 + 10 * c + (Math.floor(t * 15) % 2));
    for (let y = -r - 2; y <= r + 2; y++) for (let x = -r - 2; x <= r + 2; x++) {
      const d = Math.hypot(x, y), px = palm.x + x, py = palm.y + y;
      if (d <= r * 0.45) rect(ctx, px, py, 1, 1, RAMPS.gold[4]); else if (d <= r * 0.8) rect(ctx, px, py, 1, 1, RAMPS.gold[3]);
      else if (d <= r + 1.5 && bayer(px, py) < 0.55) rect(ctx, px, py, 1, 1, RAMPS.red[3]);
    }
    if (t >= BEAM_FICTION[0]) beam(ctx, palm, mech.project('plate'), 5, RAMPS.gold[4], RAMPS.gold[3], RAMPS.red[3], 1, t);
  }
  if (t >= BEAM_REAL[0] && t < BEAM_REAL[1]) beam(ctx, mech.project('emitter'), mech.project('plate'), 2, C.white, C.blueL, RAMPS.blue[2]);
  // gyroscope: torque arc around the chest while she tries to turn
  if (t >= 25 && t < 30) {
    const c = mech.project('coreFront'), r = 34, ph = Math.floor(t * 20);
    for (let k = 0; k < 40; k++) {
      const a = -0.4 + k / 40 * Math.PI * 1.2;
      if (((k + ph) % 6) < 3) rect(ctx, Math.round(c.x + Math.cos(a) * r), Math.round(c.y + Math.sin(a) * r * 0.35), 2, 2, C.red);
    }
    const a = -0.4 + Math.PI * 1.2, ex = Math.round(c.x + Math.cos(a) * r), ey = Math.round(c.y + Math.sin(a) * r * 0.35);
    for (let k = 0; k < 4; k++) rect(ctx, ex - k, ey - k, 1, 2 * k + 1, C.red);
  }
}
