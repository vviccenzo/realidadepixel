// Frame layout for the gamedev episode: game view on top, code editor below, lines linked to what they change.
import { C, RAMPS, bayer } from '../../common/palette.js';
import { drawText, textWidth } from '../../common/font.js';
import { drawGame, ANCH, GV, drawSteps } from './game.js';
import { drawEditor, lineScreenPos, docAt, ED } from './editor.js';
import { LINKS, CH } from './script.js';

const R = (ctx, x, y, w, h, col) => { ctx.fillStyle = col; ctx.fillRect(Math.round(x), Math.round(y), Math.round(w), Math.round(h)); };
const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
export function worldMode() { return '2d'; }
export function drawFX() {}
export function drawReel() {}
export function drawWorld2D(ctx, t) {
  R(ctx, 0, 0, 360, 640, C.ink);
  // top strip: the series name (the handle is drawn by the engine at the left)
  const title = 'FÍSICA DE JOGO · O PULO'; drawText(ctx, title, 348 - textWidth(title, 1), 60, RAMPS.lav[2], 1);
  drawGame(ctx, t);
  // links that are live now: flash their line in the editor
  const live = LINKS.filter(l => t >= l.t0 && t < l.t1);
  const pre = docAt(t);
  const flashes = [];
  const ed = drawEditor(ctx, t, []);
  drawSteps(ctx, t);
  for (const l of live) {
    const p = lineScreenPos(ed.doc, l.find, ed.scroll); const tg = ANCH[l.target]; if (!p || !tg) continue;
    const k = cl((t - l.t0) / 0.35), fade = cl((l.t1 - t) / 0.3);
    // underline the code that matters, then a dotted wire up to the thing it changes
    R(ctx, p.x0 - 1, p.y + 7, p.w + 2, 1, RAMPS.gold[3]);
    const x0 = Math.min(350, p.x0 + p.w + 4), y0 = p.y + 3, ex = tg[0], ey = tg[1];
    const n = Math.max(Math.abs(ex - x0), Math.abs(ey - y0)), m = Math.floor(n * k);
    for (let i = 0; i < m; i += 3) { const x = x0 + (ex - x0) * i / n, y = y0 + (ey - y0) * i / n; if (bayer(Math.round(x), Math.round(y)) < fade) { R(ctx, x - 1, y - 1, 3, 3, C.ink); R(ctx, x, y, 1, 1, RAMPS.gold[3]); } }
    if (k >= 1 && fade > 0.5) { R(ctx, ex - 3, ey - 3, 7, 7, C.ink); R(ctx, ex - 2, ey - 2, 5, 5, RAMPS.gold[3]); R(ctx, ex - 1, ey - 1, 3, 3, C.white); }
  }
  // bottom strip: chapter progress
  const y = 524; let x = 12; const W = 336, D = CH[CH.length - 1].t1;
  for (const c of CH) { const w = Math.round(W * (c.t1 - c.t0) / D) - 2, on = t >= c.t0 && t < c.t1, done = t >= c.t1;
    R(ctx, x, y, w, 4, done ? RAMPS.gold[1] : RAMPS.ink[2]); if (on) R(ctx, x, y, Math.round(w * (t - c.t0) / (c.t1 - c.t0)), 4, RAMPS.gold[3]); x += w + 2; }
  const ch = CH.find(c => t >= c.t0 && t < c.t1); if (ch) drawText(ctx, ch.n + '/8 · ' + ch.name, 12, y + 9, RAMPS.lav[2], 1);
}
