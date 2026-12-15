// Timing core shared by every episode. render(t) depends only on values derived here.
export const FPS = 30, W = 360, H = 640, BPM = 120, BEAT = 60 / BPM;
export const SAFE = { x0: 4, x1: 306, y0: 4, y1: 512 };   // right 15% and bottom 20% kept free of key content

export const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
export const smooth = u => { u = clamp(u, 0, 1); return u * u * (3 - 2 * u); };
export const easeIO = u => { u = clamp(u, 0, 1); return u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2; };
export const easeOutBack = u => { u = clamp(u, 0, 1); const c = 1.70158; return 1 + (c + 1) * Math.pow(u - 1, 3) + c * Math.pow(u - 1, 2); };
export const lerp = (a, b, u) => a + (b - a) * u;
// camera key: target (tx,ty,tz), distance, azimuth/elevation in degrees
export const K = (tx, ty, tz, d, az, el) => ({ tx, ty, tz, d, az, el });
export const fmt = (v, dec = 0) => {
  const s = Math.abs(v).toFixed(dec).split('.');
  s[0] = s[0].replace(/\B(?=(\d{3})+(?!\d))/g, '.');
  return (v < 0 ? '-' : '') + s.join(',');
};

// story time -> video time stretch (60 s cut of a 45 s story = 4/3); set by makeTimeline
export let STRETCH = 1;
// pop-in with a 3-frame overshoot; pop-out in 3 frames (frames counted in video time)
export function popScale(t, t0, t1) {
  if (t < t0 || t >= t1) return 0;
  const fi = Math.floor((t - t0) * FPS * STRETCH + 1e-6);
  if (fi === 0) return 0.6;
  if (fi === 1) return 1.25;
  if (fi === 2) return 0.95;
  const fo = Math.floor((t1 - t) * FPS * STRETCH + 1e-6);
  if (fo === 0) return 0.5;
  if (fo === 1) return 0.9;
  if (fo === 2) return 1.1;
  return 1;
}

export function makeTimeline(cfg) {
  const { DURATION, REAL_RATE, SPEED_KEYS, CAMERA, CHAPTERS, MAX_SLOW } = cfg;
  const S = cfg.STRETCH || 1; STRETCH = S;
  function slowAt(t) {
    let s = 1;
    for (const k of SPEED_KEYS) {
      if (t >= k.t1) { s = k.to; continue; }
      if (t > k.t0) return Math.exp(lerp(Math.log(k.from), Math.log(k.to), smooth((t - k.t0) / (k.t1 - k.t0))));
      break;
    }
    return s;
  }
  const counterAt = t => Math.round(REAL_RATE / slowAt(t));
  const segmentsAt = t => clamp(Math.round(7 * (1 - Math.log(slowAt(t)) / Math.log(MAX_SLOW))), 0, 7);
  const RES = 960, n = DURATION * RES + 2, TAU = new Float64Array(n);
  for (let i = 1; i < n; i++) TAU[i] = TAU[i - 1] + 0.5 * (1 / slowAt((i - 1) / RES) + 1 / slowAt(i / RES)) / RES;
  function procTime(t) {   // process time (real seconds of the mechanism) for story time t
    const x = clamp(t, 0, DURATION) * RES, i = Math.floor(x), f = x - i;
    return (TAU[i] + (TAU[Math.min(i + 1, n - 1)] - TAU[i]) * f) * S;
  }
  function cameraAt(t) {
    let seg = CAMERA[CAMERA.length - 1];
    for (const s of CAMERA) if (t >= s[0] && t < s[1]) { seg = s; break; }
    const u = (seg[4] || easeIO)((t - seg[0]) / (seg[1] - seg[0])), a = seg[2], b = seg[3], o = {};
    for (const k of ['tx', 'ty', 'tz', 'd', 'az', 'el']) o[k] = lerp(a[k], b[k], u);
    return o;
  }
  const chapterAt = t => CHAPTERS.find(c => t >= c.t0 && t < c.t1) || CHAPTERS[CHAPTERS.length - 1];
  const bannerT = c => c.t0 + (c.bannerDelay ?? 0.5);

  // ---- the single events list: picture and sound read the same data ----
  const ev = [];
  for (const s of CAMERA) {
    const a = s[2], b = s[3];
    const moves = Math.abs(a.d - b.d) > a.d * 0.12 || Math.abs(a.az - b.az) > 25 || Math.hypot(a.tx - b.tx, a.ty - b.ty, a.tz - b.tz) > a.d * 0.1;
    if (CHAPTERS.some(c => c.t0 === s[0] && c.t0 > 0) || s[5] === 'cut') ev.push({ t: s[0], type: 'whoosh', what: 'cut' });
    else if (moves) ev.push({ t: s[0], type: 'whoosh', what: 'move' });
  }
  ev.push({ t: cfg.TITLE.t0, type: 'thunk', what: 'title' });
  for (const c of CHAPTERS) ev.push({ t: bannerT(c), type: 'thunk', what: 'chapter ' + c.n });
  for (const l of cfg.LABELS) ev.push({ t: l.t0, type: 'blip', what: 'label ' + l.title });
  for (const i of cfg.INFOS) ev.push({ t: i.t0, type: 'blip', what: 'info' });
  for (const f of cfg.FLOWS) ev.push({ t: f.t0, type: 'flow', flow: f.type, what: 'flow ' + f.id });
  for (const k of SPEED_KEYS) ev.push({ t: k.t0, type: k.to > k.from ? 'powerdown' : 'rise', what: `${k.from}x->${k.to}x` });
  ev.push({ t: cfg.VERDICT.t0, type: 'stamp', what: 'verdict' });
  for (const e of cfg.EXTRA_EVENTS || []) ev.push(e);
  let prev = counterAt(0);
  for (let f = 1; f < DURATION * FPS; f++) {
    const v = counterAt(f / FPS);
    if (v !== prev) ev.push({ t: f / FPS, type: 'tick', what: String(v) });
    prev = v;
  }
  const EVENTS = ev.sort((a, b) => a.t - b.t || a.type.localeCompare(b.type));
  return { ...cfg, STRETCH: S, VIDEO_DURATION: DURATION * S, slowAt, counterAt, segmentsAt, procTime, cameraAt, chapterAt, bannerT, EVENTS };
}
