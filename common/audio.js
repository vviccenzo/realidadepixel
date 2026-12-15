// Soundtrack: Web Audio in an OfflineAudioContext, driven by the same EVENTS list as the picture.
// Determinism: every mix point has at most 2 inputs (float addition is commutative but not associative).
import { BEAT } from './core.js';
export const SR = 48000;
const mtof = m => 440 * Math.pow(2, (m - 69) / 12);
function mulberry32(a) { return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }

export async function renderSoundtrack(T) {
  const S = T.STRETCH || 1, DURATION = T.DURATION * S, EVENTS = T.EVENTS.map(e => ({ ...e, t: e.t * S, dur: e.dur ? e.dur * S : e.dur }));
  const { CHORDS, MEL_A, MEL_B, LAYERS, INTRO_END } = T.MUSIC;
  const BT = 60 / (T.MUSIC.BPM_VIDEO ?? 120 / S);       // video tempo; story beats land on every (S*BPM/120)-th beat
  const on = (layer, t) => LAYERS[layer].some(([a, b]) => t >= a * S - 1e-6 && t < b * S - 1e-6);
  const N = Math.ceil(DURATION * SR), ctx = new OfflineAudioContext(2, N, SR);
  const mixTree = (nodes, dest) => {
    let lv = nodes.slice();
    while (lv.length > 2) { const nx = []; for (let i = 0; i < lv.length; i += 2) { if (i + 1 >= lv.length) { nx.push(lv[i]); continue; } const g = ctx.createGain(); lv[i].connect(g); lv[i + 1].connect(g); nx.push(g); } lv = nx; }
    for (const n of lv) n.connect(dest);
  };
  const master = ctx.createGain(); master.connect(ctx.destination);
  master.gain.setValueAtTime(0, 0); master.gain.linearRampToValueAtTime(1, 0.5);
  master.gain.setValueAtTime(1, DURATION - 1); master.gain.linearRampToValueAtTime(0, DURATION);
  const musicBus = ctx.createGain(); musicBus.gain.value = 0.5;
  const duck = ctx.createGain(); musicBus.connect(duck);
  const sfxBus = ctx.createGain(); sfxBus.gain.value = 0.75;
  const procBus = ctx.createGain(); procBus.gain.value = 0.16;
  const m1 = ctx.createGain(); duck.connect(m1); sfxBus.connect(m1); m1.connect(master); procBus.connect(master);
  const MUS = [], SFX = [];
  const rnd = mulberry32(4521), noise = ctx.createBuffer(1, SR * 2, SR);
  { const d = noise.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = rnd() * 2 - 1; }
  const pw = (() => { const n = 48, re = new Float32Array(n), im = new Float32Array(n); for (let k = 1; k < n; k++) re[k] = 2 * Math.sin(k * Math.PI * 0.25) / (k * Math.PI); return ctx.createPeriodicWave(re, im); })();

  function tone(t, dur, f, vol, dest, type = 'square', pan = 0, f2 = null) {
    const o = ctx.createOscillator(); if (type === 'pulse') o.setPeriodicWave(pw); else o.type = type;
    o.frequency.setValueAtTime(f, t); if (f2) o.frequency.exponentialRampToValueAtTime(f2, t + dur);
    const g = ctx.createGain(); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(vol, t + 0.004);
    g.gain.linearRampToValueAtTime(vol * 0.7, t + Math.min(0.08, dur * 0.5)); g.gain.setValueAtTime(vol * 0.7, t + Math.max(0.01, dur - 0.03));
    g.gain.linearRampToValueAtTime(0, t + dur); g.gain.setValueAtTime(0, t + dur + 0.001);
    o.connect(g);
    if (pan) { const p = ctx.createStereoPanner(); p.pan.value = pan; g.connect(p); dest.push(p); } else dest.push(g);
    o.start(t); o.stop(t + dur + 0.02);
  }
  function nz(t, dur, vol, dest, filt = 'highpass', f0 = 2000, f1 = null, q = 0.7, off = 0) {
    const s = ctx.createBufferSource(); s.buffer = noise;
    const f = ctx.createBiquadFilter(); f.type = filt; f.frequency.setValueAtTime(f0, t); f.Q.value = q; if (f1) f.frequency.exponentialRampToValueAtTime(f1, t + dur);
    const g = ctx.createGain(); g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(0.0008, t + dur); g.gain.setValueAtTime(0, t + dur);
    s.connect(f); f.connect(g); dest.push(g); s.start(t, off % 1.5); s.stop(t + dur + 0.02);
  }
  // ---- music: 1) square bass 2) triangle arps 3) pulse lead A/B 4) noise drums ----
  const BAR = BT * 4;
  for (let bar = 0; bar * BAR < DURATION; bar++) {
    const t0 = bar * BAR, [root, triad] = CHORDS[bar % CHORDS.length], fin = t0 + BAR > DURATION - 1e-6;
    const build = T.VERDICT && t0 >= T.VERDICT.t0 * S - BAR - 1e-6 && t0 < T.VERDICT.t0 * S - 1e-6;
    if (fin) tone(t0, DURATION - t0, mtof(root), 0.32, MUS);
    else if (t0 < INTRO_END * S) for (const b of [0, 2]) tone(t0 + b * BT, BT * 1.8, mtof(root), 0.3, MUS);
    else [0, 0, 12, 0, 7, 0, 12, 7].forEach((iv, i) => tone(t0 + i * BT / 2, BT / 2 * 0.85, mtof(root + iv), 0.28, MUS));
    if (on('arp', t0) && !fin) { const ns = [triad[0], triad[1], triad[2], triad[0] + 12, triad[2], triad[1]]; for (let i = 0; i < 16; i++) tone(t0 + i * BT / 4, BT / 4 * 0.9, mtof(ns[i % 6] + 12), 0.2, MUS, 'triangle', i % 2 ? 0.35 : -0.35); }
    if (fin) for (const n of triad) tone(t0, DURATION - t0, mtof(n + 12), 0.16, MUS, "triangle");
    if (on('lead', t0) && !fin) { const sec = Math.floor(bar / 4) % 2 ? MEL_B : MEL_A; for (const [b, m, d] of sec[bar % 4]) tone(t0 + b * BT, d * BT * 0.92, mtof(m), 0.13, MUS, 'pulse', 0.1); }
    if (fin) tone(t0, 1, mtof(triad[2] + 24), 0.12, MUS, 'pulse');
    if (on('drums', t0) || build) for (let i = 0; i < 8; i++) {
      const t = t0 + i * BT / 2; if (fin && i > 0) break;
      if (build && i >= 4) { nz(t, 0.08, 0.35, MUS, 'highpass', 1500, null, 0.7, t); nz(t + BT / 4, 0.08, 0.35, MUS, 'highpass', 1700, null, 0.7, t * 1.1); continue; } // snare roll into the verdict
      if (i === 0 || i === 4 || i === 5) { tone(t, 0.14, 140, 0.55, MUS, 'sine', 0, 42); nz(t, 0.05, 0.25, MUS, 'lowpass', 900, null, 0.7, t); }
      if (i === 2 || i === 6) nz(t, 0.16, 0.45, MUS, 'highpass', 1500, null, 0.7, t * 1.3);
      nz(t, 0.035, 0.16, MUS, 'highpass', 7000, null, 0.7, t * 0.7);
    }
  }
  // ---- SFX from the shared events list ----
  const hits = [];
  for (const e of EVENTS) {
    const t = e.t;
    switch (e.type) {
      case 'whoosh': { const s = ctx.createBufferSource(); s.buffer = noise; const f = ctx.createBiquadFilter(); f.type = 'bandpass'; f.Q.value = 1.4;
        f.frequency.setValueAtTime(300, t); f.frequency.exponentialRampToValueAtTime(2600, t + 0.22); f.frequency.exponentialRampToValueAtTime(500, t + 0.55);
        const g = ctx.createGain(); g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(0.9, t + 0.18); g.gain.exponentialRampToValueAtTime(0.0005, t + 0.6); g.gain.setValueAtTime(0, t + 0.6);
        s.connect(f); f.connect(g); SFX.push(g); s.start(t, 0.3); s.stop(t + 0.65); hits.push(t); break; }
      case 'blip': tone(t, 0.05, 1320, 0.22, SFX); tone(t + 0.05, 0.07, 1760, 0.22, SFX); hits.push(t); break;
      case 'thunk': tone(t, 0.22, 190, 0.9, SFX, 'sine', 0, 50); nz(t, 0.06, 0.5, SFX, 'lowpass', 1200); hits.push(t); break;
      case 'crack': nz(t, 0.09, 1.0, SFX, 'highpass', 2200, null, 0.7, t); nz(t + 0.03, 0.05, 0.8, SFX, 'bandpass', 4200, null, 1.5, t * 1.7); tone(t, 0.12, 620, 0.5, SFX, 'square', 0, 90); nz(t + 0.06, 0.25, 0.4, SFX, 'lowpass', 900, null, 0.7, t * 0.3); hits.push(t); break;
      case 'roar': for (const [f, a] of [[62, 0.55], [93, 0.35], [124, 0.22]]) tone(t, 1.1, f * 1.3, a, SFX, 'sawtooth', 0, f); nz(t, 1.1, 0.7, SFX, 'bandpass', 500, 180, 0.9, t); hits.push(t); break;
      case 'tick': tone(t, 0.012, 3200, 0.07, SFX); break;
      case 'key': nz(t, 0.018, 0.16, SFX, 'bandpass', 2600 + (t * 997 % 1) * 1400, null, 2, t * 3.1); tone(t, 0.01, 1800 + (t * 613 % 1) * 600, 0.03, SFX); break;
      case 'jump': tone(t, 0.16, 330, 0.26, SFX, 'square', 0, 880); break;
      case 'land': tone(t, 0.09, 160, 0.4, SFX, 'triangle', 0, 70); nz(t, 0.05, 0.25, SFX, 'lowpass', 900); break;
      case 'coin': tone(t, 0.06, 988, 0.22, SFX); tone(t + 0.06, 0.22, 1319, 0.22, SFX); hits.push(t); break;
      case 'fail': tone(t, 0.5, 520, 0.25, SFX, 'square', 0, 90); hits.push(t); break;
      case 'powerdown': tone(t, 0.95, 900, 0.22, SFX, 'sawtooth', 0, 55); hits.push(t); break;
      case 'rise': tone(t, 0.95, 70, 0.22, SFX, 'sawtooth', 0, 1100); hits.push(t); break;
      case 'stamp': tone(t, 0.5, 110, 1.0, SFX, 'sine', 0, 32); tone(t, 0.3, 55, 0.5, SFX, 'square', 0, 30); nz(t, 0.4, 0.9, SFX, 'lowpass', 2500, 200, 0.8, 0.1); hits.push(t); break;
      case 'zap': tone(t, 0.35, 2400, 0.26, SFX, 'square', 0, 180); tone(t, 0.5, 120, 0.3, SFX, 'sawtooth', 0, 45); nz(t, 0.45, 0.45, SFX, 'bandpass', 3000, 400, 1.2, t); hits.push(t); break;
      case 'charge': tone(t, e.dur, 160, 0.14, SFX, 'triangle', 0, 900); tone(t, e.dur, 320, 0.05, SFX, 'square', 0, 1800); break;
      case 'flow':   // a distinct sound per flow type
        if (e.flow === 'chem') [0, 0.08, 0.16].forEach((d, i) => tone(t + d, 0.06, 600 + i * 260, 0.12, SFX, 'triangle'));
        if (e.flow === 'elec') { nz(t, 0.12, 0.35, SFX, 'bandpass', 5000, 2500, 3, t); tone(t, 0.08, 1800, 0.1, SFX, 'square', 0, 900); }
        if (e.flow === 'mech') { nz(t, 0.09, 0.4, SFX, 'lowpass', 700, null, 1, t); tone(t, 0.07, 220, 0.18, SFX, 'square', 0, 160); tone(t + 0.12, 0.05, 260, 0.12, SFX, 'square'); }
        if (e.flow === 'heat') nz(t, 0.6, 0.25, SFX, 'highpass', 4000, 1800, 0.7, t);
        if (e.flow === 'light') { tone(t, 0.4, 1200, 0.1, SFX, 'pulse', 0, 2400); tone(t + 0.05, 0.35, 1800, 0.06, SFX, 'triangle', 0, 3600); }
        break;
    }
  }
  const DUCK = Math.pow(10, -4 / 20); duck.gain.setValueAtTime(1, 0);
  const spans = [];
  for (const h of hits.sort((a, b) => a - b)) { const s = h - 0.01, e = h + 0.22; if (spans.length && s <= spans[spans.length - 1][1] + 0.2) spans[spans.length - 1][1] = Math.max(spans[spans.length - 1][1], e); else spans.push([s, e]); }
  for (const [s, e] of spans) { duck.gain.setValueAtTime(1, Math.max(0, s)); duck.gain.linearRampToValueAtTime(DUCK, s + 0.01); duck.gain.setValueAtTime(DUCK, e); duck.gain.linearRampToValueAtTime(1, e + 0.18); }
  // ---- process layer: computed sample by sample from the speed track and flow rate ----
  const pb = ctx.createBuffer(1, N, SR), pd = pb.getChannelData(0), gen = T.makeProcessAudio(SR);
  for (let n = 0; n < N; n++) pd[n] = gen(n / SR / S);   // lookups in story time, integration per video sample
  const ps = ctx.createBufferSource(); ps.buffer = pb; ps.connect(procBus); ps.start(0);
  mixTree(MUS, musicBus); mixTree(SFX, sfxBus);
  const buf = await ctx.startRendering();
  const L = Float32Array.from(buf.getChannelData(0)), R = Float32Array.from(buf.getChannelData(1));
  limit(L, R);
  return { L, R, sampleRate: SR };
}
function limit(L, R) {
  const n = L.length, look = Math.round(0.002 * SR), thr = 0.6, rel = 1 - Math.exp(-1 / (0.12 * SR)), peak = new Float32Array(n);
  for (let i = 0; i < n; i++) peak[i] = Math.max(Math.abs(L[i]), Math.abs(R[i]));
  const fut = new Float32Array(n), dq = new Int32Array(n); let h = 0, tl = 0;
  for (let j = n - 1; j >= 0; j--) { while (tl > h && peak[dq[tl - 1]] <= peak[j]) tl--; dq[tl++] = j; while (dq[h] >= j + look) h++; fut[j] = peak[dq[h]]; }
  let g = 1; for (let i = 0; i < n; i++) { const w = fut[i] > thr ? thr / fut[i] : 1; g = w < g ? w : g + (w - g) * rel; L[i] *= g; R[i] *= g; }
  let pk = 0; for (let i = 0; i < n; i++) pk = Math.max(pk, Math.abs(L[i]), Math.abs(R[i]));
  const k = Math.pow(10, -1 / 20) / pk; for (let i = 0; i < n; i++) { L[i] *= k; R[i] *= k; }
}
export function toWav({ L, R, sampleRate }) {
  const n = L.length, buf = new ArrayBuffer(44 + n * 4), v = new DataView(buf);
  const ws = (o, s) => { for (let i = 0; i < s.length; i++) v.setUint8(o + i, s.charCodeAt(i)); };
  ws(0, 'RIFF'); v.setUint32(4, 36 + n * 4, true); ws(8, 'WAVE'); ws(12, 'fmt '); v.setUint32(16, 16, true); v.setUint16(20, 1, true); v.setUint16(22, 2, true);
  v.setUint32(24, sampleRate, true); v.setUint32(28, sampleRate * 4, true); v.setUint16(32, 4, true); v.setUint16(34, 16, true); ws(36, 'data'); v.setUint32(40, n * 4, true);
  for (let i = 0; i < n; i++) { v.setInt16(44 + i * 4, Math.round(Math.max(-1, Math.min(1, L[i])) * 32767), true); v.setInt16(46 + i * 4, Math.round(Math.max(-1, Math.min(1, R[i])) * 32767), true); }
  return new Uint8Array(buf);
}
