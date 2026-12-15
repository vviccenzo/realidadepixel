// The code editor at the bottom of the screen: a monospace pixel font with lowercase, C# syntax colours,
// typing replayed from the ops in script.js, the current line, a caret, and the Unity inspector mock.
import { C, RAMPS, bayer } from '../../common/palette.js';
import { glyph } from '../../common/font.js';
import { OPS, INSPECTOR } from './script.js';

const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const R = (ctx, x, y, w, h, col) => { ctx.fillStyle = col; ctx.fillRect(Math.round(x), Math.round(y), Math.round(w), Math.round(h)); };

// ---------- lowercase + code symbols, 5 wide, 9 rows (0-1 ascender/accents, 2-6 x-height, 7-8 descender) ----------
const L = {
  a: ['.....', '.....', '.###.', '....#', '.####', '#...#', '.####'], b: ['#....', '#....', '####.', '#...#', '#...#', '#...#', '####.'],
  c: ['.....', '.....', '.###.', '#....', '#....', '#....', '.###.'], d: ['....#', '....#', '.####', '#...#', '#...#', '#...#', '.####'],
  e: ['.....', '.....', '.###.', '#...#', '#####', '#....', '.###.'], f: ['..##.', '.#...', '####.', '.#...', '.#...', '.#...', '.#...'],
  g: ['.....', '.....', '.####', '#...#', '#...#', '#...#', '.####', '....#', '.###.'], h: ['#....', '#....', '####.', '#...#', '#...#', '#...#', '#...#'],
  i: ['..#..', '.....', '.##..', '..#..', '..#..', '..#..', '.###.'], j: ['...#.', '.....', '..##.', '...#.', '...#.', '...#.', '...#.', '#..#.', '.##..'],
  k: ['#....', '#....', '#..#.', '#.#..', '##...', '#.#..', '#..#.'], l: ['.##..', '..#..', '..#..', '..#..', '..#..', '..#..', '.###.'],
  m: ['.....', '.....', '##.#.', '#.#.#', '#.#.#', '#.#.#', '#.#.#'], n: ['.....', '.....', '####.', '#...#', '#...#', '#...#', '#...#'],
  o: ['.....', '.....', '.###.', '#...#', '#...#', '#...#', '.###.'], p: ['.....', '.....', '####.', '#...#', '#...#', '#...#', '####.', '#....', '#....'],
  q: ['.....', '.....', '.####', '#...#', '#...#', '#...#', '.####', '....#', '....#'], r: ['.....', '.....', '#.##.', '##..#', '#....', '#....', '#....'],
  s: ['.....', '.....', '.####', '#....', '.###.', '....#', '####.'], t: ['.#...', '.#...', '####.', '.#...', '.#...', '.#..#', '..##.'],
  u: ['.....', '.....', '#...#', '#...#', '#...#', '#..##', '.##.#'], v: ['.....', '.....', '#...#', '#...#', '#...#', '.#.#.', '..#..'],
  w: ['.....', '.....', '#...#', '#...#', '#.#.#', '#.#.#', '.#.#.'], x: ['.....', '.....', '#...#', '.#.#.', '..#..', '.#.#.', '#...#'],
  y: ['.....', '.....', '#...#', '#...#', '#...#', '#...#', '.####', '....#', '.###.'], z: ['.....', '.....', '#####', '...#.', '..#..', '.#...', '#####'],
  ';': ['.....', '.....', '..#..', '.....', '.....', '..#..', '..#..', '.#...'], '{': ['...##', '..#..', '..#..', '.#...', '..#..', '..#..', '...##'],
  '}': ['##...', '..#..', '..#..', '...#.', '..#..', '..#..', '##...'], '[': ['.###.', '.#...', '.#...', '.#...', '.#...', '.#...', '.###.'],
  ']': ['.###.', '...#.', '...#.', '...#.', '...#.', '...#.', '.###.'], '<': ['.....', '...#.', '..#..', '.#...', '..#..', '...#.', '.....'],
  '>': ['.....', '.#...', '..#..', '...#.', '..#..', '.#...', '.....'], '&': ['.##..', '#..#.', '.##..', '.#...', '#.#.#', '#..#.', '.##.#'],
  '|': ['..#..', '..#..', '..#..', '..#..', '..#..', '..#..', '..#..'], '"': ['.#.#.', '.#.#.'], "'": ['..#..', '..#..'],
  '_': ['.....', '.....', '.....', '.....', '.....', '.....', '.....', '#####'], '#': ['.#.#.', '#####', '.#.#.', '.#.#.', '#####', '.#.#.'],
  ',': ['.....', '.....', '.....', '.....', '.....', '..#..', '..#..', '.#...'], '.': ['.....', '.....', '.....', '.....', '.....', '.....', '..#..'],
  ':': ['.....', '.....', '..#..', '.....', '.....', '..#..'], '=': ['.....', '.....', '#####', '.....', '#####'], '-': ['.....', '.....', '.....', '#####'],
  '+': ['.....', '..#..', '..#..', '#####', '..#..', '..#..'], '*': ['.....', '#.#.#', '.###.', '#####', '.###.', '#.#.#'], '/': ['....#', '...#.', '...#.', '..#..', '.#...', '.#...', '#....'],
  '!': ['..#..', '..#..', '..#..', '..#..', '..#..', '.....', '..#..'], '(': ['...#.', '..#..', '.#...', '.#...', '.#...', '..#..', '...#.'], ')': ['.#...', '..#..', '...#.', '...#.', '...#.', '..#..', '.#...'],
};
const ACC = { 'á': ['a', '...#.', '..#..'], 'ã': ['a', '.##.#', '#.##.'], 'â': ['a', '..#..', '.#.#.'], 'é': ['e', '...#.', '..#..'], 'ê': ['e', '..#..', '.#.#.'], 'í': ['ı', '...#.', '..#..'], 'ó': ['o', '...#.', '..#..'], 'õ': ['o', '.##.#', '#.##.'], 'ú': ['u', '...#.', '..#..'] };
L['ı'] = ['.....', '.....', '.##..', '..#..', '..#..', '..#..', '.###.'];
const CW = 6, LH = 10;
const cache = new Map();
function px(ch) {
  if (cache.has(ch)) return cache.get(ch);
  let out = [];
  if (L[ch]) L[ch].forEach((r, y) => { for (let x = 0; x < 5; x++) if (r[x] === '#') out.push([x, y]); });
  else if (ACC[ch]) { const [b, a0, a1] = ACC[ch]; out = px(b).filter(([, y]) => y >= 2); [a0, a1].forEach((r, y) => { for (let x = 0; x < 5; x++) if (r[x] === '#') out.push([x, y]); }); }
  else if (ch === 'ç') { out = [...px('c'), [2, 7], [1, 8], [2, 8]]; }
  else { const g = glyph(ch); const off = g.w < 5 ? Math.floor((5 - g.w) / 2) : 0; out = g.px.map(([x, y]) => [x + off, y]); }
  cache.set(ch, out); return out;
}
export function codeText(ctx, s, x, y, col) { let cx = x; for (const ch of s) { if (ch !== ' ') { ctx.fillStyle = col; for (const [gx, gy] of px(ch)) ctx.fillRect(cx + gx, y + gy, 1, 1); } cx += CW; } }

// ---------- syntax colours ----------
const COL = { kw: RAMPS.lav[2], type: RAMPS.teal[3], fn: RAMPS.blue[3], num: RAMPS.gold[3], com: RAMPS.metal[2], str: RAMPS.green[2], txt: RAMPS.bone[2], punct: RAMPS.lav[1] };
const KW = new Set(['using', 'public', 'class', 'void', 'float', 'bool', 'var', 'if', 'else', 'return', 'new', 'true', 'false', 'null', 'typeof', 'private']);
function tokens(line) {
  const out = []; let i = 0;
  while (i < line.length) {
    const rest = line.slice(i);
    if (rest.startsWith('//')) { out.push([rest, 'com']); break; }
    let m;
    if ((m = rest.match(/^[A-Za-z_][A-Za-z0-9_]*/))) { const w = m[0], nxt = line[i + w.length];
      out.push([w, KW.has(w) ? 'kw' : /^[A-Z]/.test(w) && !/^[A-Z0-9_]+$/.test(w) ? 'type' : nxt === '(' ? 'fn' : 'txt']); i += w.length; continue; }
    if ((m = rest.match(/^[0-9][0-9.,]*f?/))) { out.push([m[0], 'num']); i += m[0].length; continue; }
    if ((m = rest.match(/^"[^"]*"?/))) { out.push([m[0], 'str']); i += m[0].length; continue; }
    out.push([rest[0], /[{}()[\];.,=<>+\-*/&|!]/.test(rest[0]) ? 'punct' : 'txt']); i++;
  }
  return out;
}

// ---------- replay the ops up to time t ----------
export function docAt(t) {
  let name = '', text = '', caret = 0, sel = null, insp = false, lastType = -9;
  for (const o of OPS) {
    if (o.t > t) break;
    if (o.op === 'file') { name = o.name; text = o.text; caret = text.length; insp = false; }
    else if (o.op === 'inspector') { insp = true; name = 'Inspector'; }
    else if (o.op === 'move') { const k = text.indexOf(o.find); if (k >= 0) caret = k + o.find.length; }
    else if (o.op === 'type') { const n = Math.min(o.text.length, Math.floor((t - o.t) * o.cps)); text = text.slice(0, caret) + o.text.slice(0, n) + text.slice(caret); caret += n; if (n > 0) lastType = o.t + n / o.cps; }
    else if (o.op === 'replace') { const k = text.indexOf(o.find); if (k < 0) continue; const u = t - o.t;
      if (u < 0.45) { sel = [k, k + o.find.length]; caret = k + o.find.length; }
      else { sel = null; const n = Math.min(o.repl.length, Math.floor((u - 0.45) * o.cps)); text = text.slice(0, k) + o.repl.slice(0, n) + text.slice(k + o.find.length); caret = k + n; lastType = t; } }
  }
  return { name, text, caret, sel, insp, typing: t - lastType < 0.25 };
}

// ---------- draw ----------
export const ED = { x: 0, y: 340, w: 360, h: 172 };
export function lineScreenPos(doc, find, scroll) {
  const lines = doc.text.split('\n'); const i = lines.findIndex(l => l.includes(find)); if (i < 0) return null;
  const y = ED.y + 15 + (i - scroll) * LH; if (y < ED.y + 12 || y > ED.y + ED.h - 6) return null;
  const col = lines[i].indexOf(find);
  return { x: 22 + (lines[i].length) * CW + 4, y: y + 3, line: i, x0: 22 + col * CW, w: find.length * CW };
}
export function drawEditor(ctx, t, flashes) {
  const d = docAt(t), E = ED;
  R(ctx, E.x, E.y, E.w, E.h, C.ink);
  // tab bar
  R(ctx, E.x, E.y, E.w, 12, RAMPS.ink[2]);
  const tabW = d.name.length * CW + 18; R(ctx, 4, E.y + 1, tabW, 11, C.ink); R(ctx, 4, E.y + 1, tabW, 1, RAMPS.gold[2]);
  R(ctx, 8, E.y + 5, 3, 3, d.insp ? RAMPS.lav[2] : RAMPS.teal[3]); codeText(ctx, d.name, 14, E.y + 2, C.cream);
  codeText(ctx, d.insp ? 'Unity' : 'C#', E.w - (d.insp ? 36 : 18), E.y + 2, RAMPS.lav[1]);
  if (d.insp) { drawInspector(ctx, t); return { doc: d, scroll: 0 }; }
  const lines = d.text.split('\n');
  // caret line/col
  const before = d.text.slice(0, d.caret).split('\n'), cLine = before.length - 1, cCol = before[before.length - 1].length;
  const VIS = Math.floor((E.h - 16) / LH);
  const scroll = Math.max(0, Math.min(cLine - VIS + 3, lines.length - VIS));
  for (let i = scroll; i < Math.min(lines.length, scroll + VIS); i++) {
    const y = E.y + 15 + (i - scroll) * LH;
    if (i === cLine) R(ctx, 0, y - 2, E.w, LH, RAMPS.ink[1]);
    for (const f of flashes) if (f.line === i) R(ctx, 0, y - 2, E.w, LH, f.k > 0.5 ? RAMPS.gold[0] : RAMPS.ink[2]);
    codeText(ctx, String(i + 1).padStart(2, ' '), 2, y, i === cLine ? RAMPS.lav[2] : RAMPS.lav[0]);
    R(ctx, 16, y - 2, 1, LH, RAMPS.ink[2]);
    let x = 22, k = 0;
    for (const [s, kind] of tokens(lines[i])) {
      // selection highlight (replace op)
      for (let j = 0; j < s.length; j++) {
        const abs = lines.slice(0, i).reduce((a, l) => a + l.length + 1, 0) + k + j;
        if (d.sel && abs >= d.sel[0] && abs < d.sel[1]) R(ctx, x + j * CW - 1, y - 2, CW, LH, RAMPS.blue[1]);
      }
      codeText(ctx, s, x, y, COL[kind]); x += s.length * CW; k += s.length;
    }
  }
  // caret: solid while typing, blinking when idle
  if (d.typing || Math.floor(t * 2.2) % 2 === 0) { const y = E.y + 15 + (cLine - scroll) * LH; if (y < E.y + E.h - 4) R(ctx, 22 + cCol * CW, y - 1, 2, 9, RAMPS.gold[3]); }
  // scroll bar
  if (lines.length > VIS) { const h = Math.max(10, (E.h - 16) * VIS / lines.length), y = E.y + 14 + (E.h - 18 - h) * scroll / Math.max(1, lines.length - VIS); R(ctx, E.w - 3, y, 2, h, RAMPS.lav[0]); }
  return { doc: d, scroll };
}
function drawInspector(ctx, t) {
  let y = ED.y + 18;
  for (const [t0, kind, name, val] of INSPECTOR) {
    if (t < t0) break;
    const pop = t - t0 < 0.12 ? 1 : 0;
    if (kind === 'obj') { R(ctx, 6, y - 2, 348, 13, RAMPS.ink[2]); R(ctx, 10, y + 1, 7, 7, RAMPS.blue[3]); codeText(ctx, name, 22, y + 1, C.white); y += 16; continue; }
    if (kind === 'comp') { R(ctx, 6, y - 2, 348, 12, pop ? RAMPS.gold[1] : RAMPS.ink[3]); R(ctx, 10, y + 1, 6, 6, RAMPS.teal[3]); codeText(ctx, name, 22, y, C.white); y += 13; continue; }
    if (kind === 'child') { codeText(ctx, '> ' + name, 14, y, RAMPS.gold[3]); codeText(ctx, val, 120, y, RAMPS.lav[1]); y += 12; continue; }
    codeText(ctx, name, 22, y, RAMPS.lav[2]); R(ctx, 170, y - 2, 170, 11, pop ? RAMPS.gold[1] : RAMPS.ink[2]); codeText(ctx, val, 174, y, C.cream); y += 12;
  }
}
