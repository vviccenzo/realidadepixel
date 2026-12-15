// Episode A 2D FX: fiction beam + palm glow, reality laser line. Drawn after flows, before callouts.
import { C, bayer } from '../../common/palette.js';
import { rect } from '../../common/hud.js';
import { BEAM_FICTION, BEAM_REAL, PLATE_X } from './timeline.js';

function beam(ctx, a, b, w, core, mid, glow) {
  const dx = b.x - a.x, dy = b.y - a.y, n = Math.max(Math.abs(dx), Math.abs(dy), 1);
  for (let k = 0; k <= n; k++) {
    const x = Math.round(a.x + dx * k / n), y = Math.round(a.y + dy * k / n);
    for (let o = -w; o <= w; o++) {
      const yy = y + o, ao = Math.abs(o);
      if (ao === w) { if (bayer(x, yy) < 0.5) rect(ctx, x, yy, 1, 1, glow); }
      else rect(ctx, x, yy, 1, 1, ao <= w / 3 ? core : mid);
    }
  }
}
export function drawFX(ctx, t, mech) {
  const palm = mech.project('palm');
  if (t >= 2.5 && t < BEAM_FICTION[1]) {            // fiction: charge glow in the palm, then a fat beam
    const c = Math.min(1, (t - 2.5) / 1.0), r = Math.round(3 + 9 * c + (Math.floor(t * 15) % 2));
    for (let y = -r - 2; y <= r + 2; y++) for (let x = -r - 2; x <= r + 2; x++) {
      const d = Math.hypot(x, y), px = palm.x + x, py = palm.y + y;
      if (d <= r * 0.45) rect(ctx, px, py, 1, 1, C.white); else if (d <= r * 0.8) rect(ctx, px, py, 1, 1, C.blueL);
      else if (d <= r + 1.5 && bayer(px, py) < 0.55) rect(ctx, px, py, 1, 1, '#2f62d6');
    }
    if (t >= BEAM_FICTION[0]) beam(ctx, palm, mech.project('plate'), 4, C.white, C.blueL, '#2f62d6');
  }
  if (t >= BEAM_REAL[0] && t < BEAM_REAL[1]) beam(ctx, mech.project('emitter'), mech.project('plate'), 2, C.white, C.blueL, '#2f62d6');
}
