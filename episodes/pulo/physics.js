// The same physics the Unity script does: semi-implicit Euler at a fixed 0.02 s step (FixedUpdate, 50 Hz).
export const G = 9.8, DT = 0.02;
export const LEVELS = {
  A: { pit: [3.6, 8.1], chest: 13.6 },   // a 4.5 m gap and a chest
  B: { pit: null, chest: null },         // flat ground
};
const overPit = (lv, x) => lv.pit && x > lv.pit[0] + 0.25 && x < lv.pit[1] - 0.25;
// take: { t0, level, x0, y0, vx, runAt, stopX, jumpAtX, hold, presses:[[a,b]] (seconds after t0, sim time),
//         mode: 'height'|'v0', h, v0, gScale, fallMul, lowMul, applyAt (absolute t: jumps pressed before it do nothing), timeMap }
export function simTime(tk, t) { const tl = Math.max(0, t - tk.t0); return tk.timeMap ? tk.timeMap(tl) : tl * (tk.timeScale || 1); }
export function simulate(tk, t) {
  const lv = LEVELS[tk.level || 'B'], gs = tk.gScale ?? 1, g = -G * gs, fm = tk.fallMul ?? 1, lm = tk.lowMul ?? 1;
  const v0 = tk.mode === 'v0' ? tk.v0 : Math.sqrt(2 * G * gs * (tk.h ?? 3));
  const T = simTime(tk, t), n = Math.floor(T / DT), fr = T / DT - n;
  let x = tk.x0 ?? 0, y = tk.y0 ?? 0, vy = 0, vx = 0, grounded = y <= 0, jumped = false, dead = false, airT = 0;
  const presses = (tk.presses || []).map(p => [...p]); let pressQ = false;
  const ev = [], trail = []; let prev = null, jumpIdx = -1;
  const st = () => ({ x, y, vy, vx, grounded, dead });
  for (let i = 0; i <= n; i++) {
    const tt = i * DT, abs = tk.t0 + (tk.timeMap || tk.timeScale ? null : tt);
    prev = st();
    if (i === n) break;
    // input (Update): presses, or the automatic jump at the ledge
    for (const p of presses) if (!p.done && tt >= p[0]) { p.done = true; pressQ = true; p.abs = tk.t0 + p[0] / (tk.timeScale || 1); }
    if (tk.jumpAtX != null && !jumped && grounded && x >= tk.jumpAtX) { presses.push([tt, tt + (tk.hold ?? 1), true]); presses[presses.length - 1].done = true; pressQ = true; jumped = true; }
    const held = presses.some(p => tt >= p[0] && tt < p[1]);
    // run
    const running = tt >= (tk.runAt ?? 0) && (tk.stopX == null || x < tk.stopX);
    if (grounded) vx = running ? (tk.vx ?? 0) : vx * 0.7;
    // FixedUpdate
    if (pressQ && grounded && (tk.applyAt == null || tk.t0 + tt >= tk.applyAt)) { vy = v0; grounded = false; ev.push({ t: tt, type: 'jump', x, y }); jumpIdx = i; airT = 0; }
    pressQ = false;
    if (!grounded) {
      if (vy < 0) vy += g * (fm - 1) * DT; else if (vy > 0 && !held) vy += g * (lm - 1) * DT;
      vy += g * DT;
    }
    x += vx * DT; y += vy * DT;
    if (!grounded) { airT += DT; if ((i - jumpIdx) % 5 === 0 && !dead) trail.push([tt, x, y, vy]); }
    if (y <= 0 && !overPit(lv, x) && y > -0.35) {
      if (!grounded) ev.push({ t: tt, type: 'land', x, vy });
      y = 0; vy = 0; grounded = true;
    } else if (y > 0 || overPit(lv, x)) grounded = false;
    if (y < -0.35 && lv.pit) { if (!ev.some(e => e.type === 'pit')) ev.push({ t: tt, type: 'pit', x }); x = Math.min(Math.max(x, lv.pit[0] + 0.35), lv.pit[1] - 0.35); vx = 0; }
    if (y < -14) { dead = true; y = -14; vy = 0; }
  }
  const nx = { ...prev };
  // interpolate one more step for smooth motion at 30 fps
  if (!prev.grounded || prev.vx) { nx.x = prev.x + prev.vx * DT * fr; nx.y = prev.y + prev.vy * DT * fr; if (!overPit(lv, nx.x) && nx.y < 0 && nx.y > -0.35) nx.y = 0; }
  return { ...nx, T, events: ev, trail, v0, airT };
}
