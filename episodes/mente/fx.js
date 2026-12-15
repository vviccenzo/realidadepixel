// Frame composition for "ler mentes": low-res pixel world (x2), then full-res bubbles, labels and titles.
import { C, RAMPS, bayer } from '../../common/palette.js';
import { drawText, textWidth } from '../../common/font.js';
import { LW, LH, R, cl, sm, rng, LOOKS, POSE, person } from './art.js';
import { drawScene, B } from './scenes.js';

export function worldMode() { return '2d'; }
export function drawFX() {}
export function drawReel() {}
let low = null, L = null, tmp = null, T2 = null;
const COLS = { white: C.white, gold: RAMPS.gold[3], teal: RAMPS.teal[3], red: RAMPS.red[3], cream: C.cream };
function out(ctx, s, x, y, col, sc = 1) { for (const [dx, dy] of [[-1, 0], [1, 0], [0, -1], [0, 1], [-1, -1], [1, 1], [-1, 1], [1, -1]]) drawText(ctx, s, x + dx, y + dy, C.ink, sc); drawText(ctx, s, x, y, col, sc); }

const TITLES_ = [
  [0.2, 6.1, 96, [['E SE VOCÊ PUDESSE', 2, 'white'], ['LER MENTES?', 3, 'gold']]],
  [6.8, 9.1, 96, [['DÁ PRA CAPTAR', 2, 'white'], ['UM PENSAMENTO?', 3, 'gold']]],
  [9.4, 12.0, 96, [['PENSAR = CORRENTE', 2, 'white'], ['ELÉTRICA NOS NEURÔNIOS', 2, 'gold']]],
  [12.0, 15.5, 96, [['E TODA CORRENTE GERA', 2, 'white'], ['UM CAMPO MAGNÉTICO', 2, 'teal']]],
  [15.8, 18.0, 96, [['O CAMPO DA TERRA', 2, 'white'], ['MEXE A BÚSSOLA', 2, 'teal']]],
  [18.0, 19.6, 96, [['E O DO CÉREBRO?', 2, 'white']]],
  [19.8, 25.1, 96, [['SE O CAMPO DA TERRA', 2, 'white'], ['FOSSE O EVEREST...', 2, 'teal'], ['O DO CÉREBRO SERIA', 2, 'white', 22.2], ['UMA FOLHA DE PAPEL', 2, 'red', 22.2]]],
  [25.4, 26.6, 96, [['QUANTO MAIS LONGE...', 2, 'white']]],
  [26.6, 28.0, 96, [['DOBROU A DISTÂNCIA?', 2, 'white'], ['SINAL ÷8 (2X2X2)', 2, 'gold']]],
  [28.0, 29.8, 96, [['TRIPLICOU?', 2, 'white'], ['SINAL ÷27 (3X3X3)', 2, 'gold']]],
  [29.8, 31.8, 96, [['1 M = 25X MAIS LONGE', 2, 'white'], ['SINAL ÷15.625', 3, 'red']]],
  [31.8, 35.5, 96, [['E A CIDADE FAZ UM RUÍDO', 2, 'white'], ['1 MILHÃO DE X MAIOR', 2, 'red'], ['POR ISSO O APARELHO REAL', 1, 'cream', 33.4], ['FICA NUMA SALA BLINDADA', 1, 'cream', 33.4]]],
  [35.8, 37.9, 96, [['DE LONGE: IMPOSSÍVEL', 2, 'red'], ['E DE PERTO?', 3, 'gold']]],
  [38.1, 41.5, 96, [['SEM CIRURGIA:', 2, 'white'], ['RESSONÂNCIA MAGNÉTICA', 2, 'teal']]],
  [41.7, 45.3, 96, [['PASSO 1: TREINO', 2, 'white'], ['16 H OUVINDO HISTÓRIAS', 2, 'gold']]],
  [45.5, 47.9, 96, [['PASSO 2:', 2, 'white'], ['UMA FRASE NOVA', 2, 'gold']]],
  [47.9, 50.3, 96, [['LÊ A IDEIA,', 3, 'gold'], ['NÃO AS PALAVRAS', 2, 'white']]],
  [50.5, 53.3, 96, [['NA ANA, O DO BETO', 2, 'white'], ['NÃO FUNCIONA', 3, 'red'], ['CADA CÉREBRO É DIFERENTE', 1, 'cream', 51.4]]],
  [53.5, 56.5, 96, [['E SE ELE NÃO QUISER?', 2, 'white'], ['É SÓ PENSAR', 2, 'white', 54.6], ['EM OUTRA COISA', 2, 'red', 54.6]]],
  [56.7, 60.1, 96, [['OUTRO CAMINHO:', 2, 'white'], ['IMPLANTE NO CÉREBRO', 2, 'teal'], ['SENSORES NA ÁREA DA FALA', 1, 'cream', 57.6], ['4 PACIENTES COM PARALISIA · 2025', 1, 'cream', 58.2]]],
  [60.3, 63.1, 96, [['ELE SÓ IMAGINA FALAR...', 2, 'white'], ['A MÁQUINA ESCREVE', 2, 'teal']]],
  [63.1, 65.1, 96, [['ACERTA ATÉ 74%', 2, 'gold'], ['QUASE 3 EM CADA 4', 2, 'white']]],
  [65.3, 67.4, 96, [['PROBLEMA: ELA LERIA', 2, 'white'], ['ATÉ O QUE ELE', 2, 'white'], ['NÃO QUER DIZER', 2, 'red']]],
  [67.4, 70.1, 96, [['SOLUÇÃO:', 2, 'white'], ['SENHA MENTAL', 3, 'gold'], ['SENHA RECONHECIDA EM +98%', 1, 'cream', 68.6]]],
  [70.3, 76.7, 96, [['3 JEITOS DE LER MENTE', 2, 'cream']]],
  [76.9, 82.3, 96, [['LER O METRÔ LOTADO?', 2, 'white']]],
  [82.5, 86.9, 96, [['VEREDITO DO WATT', 2, 'gold']]],
];
export const TITLE_TIMES = TITLES_.map(x => x[0]);

function bubble(ctx, b, t) {
  if (b.pop < 0) return;
  const X = b.x * 2, Y = b.y * 2;
  if (b.pop < 0.07) { R(ctx, X - 3, Y - 10, 7, 7, C.ink); R(ctx, X - 2, Y - 9, 5, 5, RAMPS.bone[3]); return; }
  const lines = [b.text, b.line2].filter(s => s != null && s !== '');
  const bs = b.sc || 1, lh = 7 * bs + 3, w = Math.max(b.icon ? 22 : 0, ...lines.map(s => textWidth(s, bs))) + 10, h = lines.length * lh + (b.icon ? 18 : 0) + 6;
  const r = rng(Math.floor(t * 20) + b.x);
  let x = Math.round(Math.max(4, Math.min(356 - w, X - w / 2))) + Math.round((r() - 0.5) * 2 * (b.jit || 0)), y = Math.round(Y - h - 12 + (b.pop < 0.14 ? -2 : 0)) + Math.round((r() - 0.5) * 2 * (b.jit || 0));
  R(ctx, x - 1, y, w + 2, h, C.ink); R(ctx, x, y - 1, w, h + 2, C.ink); R(ctx, x, y, w, h, RAMPS.bone[3]); R(ctx, x, y + h - 2, w, 2, RAMPS.bone[2]);
  for (const [dx, dy, s] of [[0, 3, 3], [-2, 8, 2]]) { R(ctx, X + dx - 1, y + h + dy - 1, s + 2, s + 2, C.ink); R(ctx, X + dx, y + h + dy, s, s, RAMPS.bone[3]); }
  lines.forEach((s, i) => drawText(ctx, s, x + 5, y + 4 + i * lh, b.noise ? RAMPS.red[1] : C.ink, bs));
  if (b.icon === 'apple') { const ax = x + w / 2, ay = y + 11; for (let yy = -5; yy <= 5; yy++) for (let xx = -5; xx <= 5; xx++) if (xx * xx + yy * yy <= 26) R(ctx, ax + xx, ay + yy, 1, 1, RAMPS.red[2]); R(ctx, ax - 3, ay - 3, 2, 2, RAMPS.red[4]); R(ctx, ax, ay - 9, 1, 4, RAMPS.hair[2]); R(ctx, ax + 1, ay - 9, 4, 2, RAMPS.green[1]); }
  if (b.noise) for (let k = 0; k < 30 * b.noise; k++) R(ctx, x + r() * w, y + r() * h, 1, 1, r() > 0.5 ? RAMPS.lav[1] : C.ink);
}
function label(ctx, l, t) {
  const w = textWidth(l.text, l.sc); let x = l.right ? l.x * 2 - w : l.center ? l.x * 2 - Math.round(w / 2) : l.x * 2, y = l.y * 2;
  if (l.shake) { x += Math.round(Math.sin(t * 80) * 2); y += Math.round(Math.cos(t * 70) * 2); }
  if (l.arrow) { const [ax, ay] = l.arrow; const n = 30; for (let i = 0; i < n; i += 2) R(ctx, x + (ax * 2 - x) * i / n, y + 10 + (ay * 2 - y - 10) * i / n, 2, 2, COLS.gold); }
  out(ctx, l.text, x, y, l.col, l.sc);
}
function vhs(ctx, t, k) {
  const src = ctx.getImageData(0, 0, 360, 640), s = new Uint32Array(src.data.buffer), d = new Uint32Array(s.length);
  for (let y = 0; y < 640; y++) { const off = Math.round(k * (Math.sin(y * 0.05 + t * 40) * 3 + (Math.sin(y * 0.9 + t * 70) > 0.96 ? 14 : 0))); for (let x = 0; x < 360; x++) d[y * 360 + x] = s[y * 360 + Math.min(359, Math.max(0, x + off))]; }
  src.data.set(new Uint8ClampedArray(d.buffer)); ctx.putImageData(src, 0, 0);
  for (let y = Math.floor(t * 300) % 640, i = 0; i < 3; i++, y = (y + 211) % 640) R(ctx, 0, y, 360, 1, C.cream);
  out(ctx, 'REBOBINANDO...', 16, 470, C.white, 2);
}
export function drawWorld2D(ctx, t) {
  if (!low) { low = document.createElement('canvas'); low.width = LW; low.height = LH; L = low.getContext('2d'); tmp = document.createElement('canvas'); tmp.width = 90; tmp.height = 90; T2 = tmp.getContext('2d'); }
  const ov = []; drawScene(L, ov, t);
  // lying person (scanner): draw upright into a scratch canvas and rotate it 90 degrees (lossless)
  if (ov.lying) { const o = ov.lying; T2.clearRect(0, 0, 90, 90); person(T2, 45, 86, LOOKS[o.look], POSE.idle(0), { eyes: o.eyes, implant: o.implant, t });
    L.save(); if (o.headLeft) { L.translate(o.x - 5, o.y + 35); L.scale(-1, 1); } else L.translate(o.x - 5, o.y + 35); L.rotate(Math.PI / 2); L.drawImage(tmp, -86, -45); L.restore(); }
  ctx.imageSmoothingEnabled = false;
  if (ov.zoom && ov.zoom.k > 1.01) { const k = ov.zoom.k, w = LW / k, h = LH / k; ctx.drawImage(low, Math.max(0, Math.min(LW - w, ov.zoom.x - w / 2)), Math.max(0, Math.min(LH - h, ov.zoom.y - h / 2)), w, h, 0, 0, 360, 640); }
  else ctx.drawImage(low, 0, 0, LW, LH, 0, 0, 360, 640);
  const zooming = ov.zoom && ov.zoom.k > 1.2;
  if (!zooming) for (const o of ov) {
    if (o.k === 'bubble') bubble(ctx, o, t);
    if (o.k === 'label') label(ctx, o, t);
    if (o.k === 'shopSigns') { [['PADARIA', 4, 54, RAMPS.gold[3]], ['FARMÁCIA', 62, 56, RAMPS.green[2]], ['PIZZA', 122, 54, RAMPS.red[3]]].forEach(([s2, x, w, col]) => drawText(ctx, s2, (x + w / 2) * 2 - Math.round(textWidth(s2, 1) / 2), (238 - 49) * 2 + 2, col, 1)); }
    if (o.k === 'typing') { const u = o.u, x = o.x * 2 + 4, y = o.y * 2 + 6, s1 = 'EU QUERO'.slice(0, Math.max(0, Math.floor((u - 0.4) * 8)));
      drawText(ctx, s1, x, y, RAMPS.green[2], 1); if (u > 1.6) drawText(ctx, 'ÁGUIA', x, y + 11, RAMPS.red[3], 1); if (u > 2.4) drawText(ctx, '(ÁGUA)', x + 36, y + 11, RAMPS.lav[2], 1);
      if (u > 2.8) { const s3 = '74% DE ACERTO'; out(ctx, s3, x, y + 26, RAMPS.gold[3], 1); } }
    if (o.k === 'meter') { const x = 214, y = 196; R(ctx, x - 4, y - 4, 140, 46, C.ink); drawText(ctx, 'SINAL ' + (o.pct >= 0.1 ? Math.round(o.pct * 100) + '%' : (o.pct * 100).toFixed(o.pct > 0.001 ? 1 : 3).replace('.', ',') + '%'), x, y, RAMPS.teal[3], 1); R(ctx, x, y + 11, 128, 8, RAMPS.ink[2]); R(ctx, x, y + 11, Math.max(1, Math.round(128 * o.level)), 8, RAMPS.teal[3]);
      drawText(ctx, 'RUÍDO', x, y + 23, RAMPS.red[3], 1); R(ctx, x + 36, y + 23, 92, 7, RAMPS.ink[2]); R(ctx, x + 36, y + 23, Math.round(92 * o.noise * (0.85 + 0.15 * Math.sin(t * 30))), 7, RAMPS.red[2]); }
    if (o.k === 'screen') { const x = o.x * 2 + 4, y = o.y * 2 + 6;
      if (o.garbage) { const r = rng(Math.floor(t * 15)); for (let i = 0; i < 2; i++) drawText(ctx, Array.from({ length: 12 }, () => '#@%&?!*'[Math.floor(r() * 7)]).join(''), x + 4, y + 6 + i * 20, RAMPS.red[3], 2); }
      else if (o.text) out(ctx, o.text, x + (o.small ? 4 : 6), y + (o.small ? 2 : 8), o.ok ? RAMPS.green[2] : RAMPS.red[3], o.small ? 1 : 2); }
    if (o.k === 'hours') out(ctx, o.h + ' H', o.x * 2, o.y * 2 - 4, RAMPS.gold[3], 3);
    if (o.k === 'bill') { const u = o.u, cx = s2 => 153 - textWidth(s2[0], s2[1]) / 2;
      const put = (txt, sc, y, col) => out(ctx, txt, cx([txt, sc]), y, col, sc);
      if (u > 0.4 && u < 2.6) { put('CADA PASSAGEIRO:', 2, 132, C.white); if (u > 0.9) put('16 H NO SCANNER', 3, 156, RAMPS.gold[3]); if (u > 1.6) put('+ QUERER COLABORAR', 2, 190, RAMPS.red[3]); }
      if (u >= 2.6) { const v = u - 2.0; put('200 PESSOAS X 16 H', 2, 132, C.white);
        if (v > 1.2) { const n = Math.round(3200 * sm((v - 1.2) / 1.0)); put(n.toLocaleString('pt-BR') + ' HORAS', 3, 156, RAMPS.gold[3]); }
        if (v > 2.6) put('= 133 DIAS SEM PARAR', 2, 190 - (v - 2.6 < 0.07 ? 2 : 0), RAMPS.red[3]); } }
    if (o.k === 'watt') { const u = o.u;
      if (u > 1.0 && u < 1.8) out(ctx, 'TOC TOC', 232, 196, C.white, 1);
      if (u > 2.0 && u < 2.9) out(ctx, '?', 248, 150, C.white, 3);
      if (u > 1.5) { const s1 = 'À DISTÂNCIA:', s2 = 'IMPOSSÍVEL', p = u - 1.5 < 0.08 ? 1 : 0, w = textWidth(s2, 3 + p), x = 153 - w / 2, y = 300;
        out(ctx, s1, 153 - textWidth(s1, 2) / 2, y - 22, C.white, 2); R(ctx, x - 8, y - 6, w + 16, 34 + p * 6, RAMPS.red[2]); R(ctx, x - 5, y - 3, w + 10, 28 + p * 6, C.ink); drawText(ctx, s2, x, y + 2, RAMPS.red[3], 3 + p); }
      if (u > 2.4) { const a = 'COM IMPLANTE', b = 'E SENHA MENTAL:', c = 'JÁ EXISTE'; out(ctx, a, 153 - textWidth(a, 2) / 2, 352, C.white, 2); out(ctx, b, 153 - textWidth(b, 2) / 2, 372, C.white, 2); out(ctx, c, 153 - textWidth(c, 3) / 2, 394, RAMPS.teal[3], 3); }
      if (u > 3.3) { const s = 'ACERTA ATÉ 74% DAS PALAVRAS'; out(ctx, s, 153 - textWidth(s, 1) / 2, 430, C.cream, 1); } }
  }
  for (const [t0, t1, y0, lines] of TITLES_) if (t >= t0 && t < t1) { let y = y0; lines.forEach(([s, sc, col, at], i) => { const age = t - (at ?? t0 + i * 0.15); if (age < 0) { y += 7 * sc + 8; return; } const p = age < 0.06 ? 1 : 0; out(ctx, s, Math.round(153 - textWidth(s, sc + p) / 2), y - p * 2, COLS[col], sc + p); y += 7 * sc + 8; }); }
  if (ov.vhs) vhs(ctx, t, 1);
}
