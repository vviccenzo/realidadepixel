import { W, H, FPS } from './core.js';
import T from '@ep/timeline.js';
import { quantize } from './palette.js';
import { THREE } from './materials.js';
import { Mechanism } from '@ep/scene.js';
import { drawFX } from '@ep/fx.js';
import * as FXM from '@ep/fx.js';
import { makeBackground, drawParticles, drawShellOutline, Layout, drawHUD, drawBudget, drawLegend, drawWatermark, titleBanner, chapterBanner, callout, infoBox, drawGauge, drawGap, drawVerdict } from './hud.js';
import { drawFlows, drawPuffs, drawNode } from './flow.js';
import { renderSoundtrack, toWav } from './audio.js';
import { drawText, textWidth } from './font.js';
import { C } from './palette.js';

const glCanvas = document.createElement('canvas'); glCanvas.width = W; glCanvas.height = H;
const out = document.getElementById('screen'); out.width = W; out.height = H;
const ctx = out.getContext('2d', { willReadFrequently: true }); ctx.imageSmoothingEnabled = false;
const mech = new Mechanism(glCanvas, T);
const bg = makeBackground(ctx);
const S = T.STRETCH, DURATION = T.VIDEO_DURATION;   // render() takes VIDEO time; everything inside runs on story time

function composite3D(t, camKey) {
  ctx.putImageData(bg, 0, 0);
  drawParticles(ctx, t);
  const st = mech.render(t, camKey);
  ctx.drawImage(glCanvas, 0, 0);
  const img = ctx.getImageData(0, 0, W, H);
  quantize(img.data, W, H);
  ctx.putImageData(img, 0, 0);
  return st;
}
// One global function: the whole frame from time alone.
function render(tv) {
  tv = Math.max(0, Math.min(DURATION - 1e-6, tv));
  const t = tv / S;
  if (T.STYLE === 'reel') return renderReel(t);
  const st = composite3D(t);
  const img = ctx.getImageData(0, 0, W, H);
  mech.post(img.data);                                    // outline / AO / highlight pass
  ctx.putImageData(img, 0, 0);
  drawShellOutline(ctx, mech.mask, st.shell);
  drawFlows(ctx, t, T, mech);                              // flows
  for (const Nd of T.NODES) drawPuffs(ctx, t, T, mech, Nd);
  drawFX(ctx, t, mech, st, T);                                // FX
  // layout: reserve fixed elements first, then place callouts / boxes in free space
  const L = new Layout();
  L.reserve({ x: 0, y: 0, w: W, h: 66 });
  L.reserve({ x: 0, y: 488, w: W, h: H - 488 });
  const ch = T.chapterAt(t);
  titleBanner(null, T.TITLE, t, L);
  chapterBanner(null, ch, T.bannerT(ch), ch.t1, t, L);
  if (T.GAP) drawGap(null, t, T.GAP, L);
  drawVerdict(null, t, T.VERDICT, L);
  for (const b of FXM.fxBoxes?.(t, T) ?? []) L.reserve(b);
  L.anchorBoxes = [];
  for (const it of [...T.LABELS, ...T.NODES]) if (t >= it.t0 && t < it.t1) { const p = mech.project(it.anchor); if (p.z <= 1) L.anchorBoxes.push({ x: p.x - 5, y: p.y - 5, w: 10, h: 10 }); }
  for (const I of T.INFOS) infoBox(ctx, I, t, L);
  for (const Lb of T.LABELS) callout(ctx, Lb, t, mech, L);
  for (const Nd of T.NODES) drawNode(ctx, t, T, mech, Nd, L);
  for (const G of T.GAUGES) drawGauge(ctx, t, T, G, L);
  if (T.GAP) drawGap(ctx, t, T.GAP, new Layout());
  drawLegend(ctx, T.legendAt(t), new Layout());
  FXM.drawOverlay?.(ctx, t, mech, T);
  drawWatermark(ctx, T.WATERMARK);
  drawHUD(ctx, t, T, new Layout());
  drawBudget(ctx, t, T, new Layout());
  chapterBanner(ctx, ch, T.bannerT(ch), ch.t1, t, new Layout());
  titleBanner(ctx, T.TITLE, t, new Layout());
  drawVerdict(ctx, t, T.VERDICT, new Layout());
  return st;
}
// reel style: one continuous world, no panels; the episode draws labels, pill and transitions
function renderReel(t) {
  const mode = FXM.worldMode(t);
  let st = null;
  if (mode === '2d') FXM.drawWorld2D(ctx, t);
  else if (mode === '3d') {
    st = composite3D(t);
    const img = ctx.getImageData(0, 0, W, H); mech.post(img.data); ctx.putImageData(img, 0, 0);
    drawFX(ctx, t, mech, st, T);
  }
  FXM.drawReel(ctx, t, mech, T);
  if (mode !== 'card') drawWatermark(ctx, T.WATERMARK);
  return st;
}
window.render = render;
window.seek = t => { render(t); };
function b64(bytes) { let s = ''; for (let i = 0; i < bytes.length; i += 0x8000) s += String.fromCharCode.apply(null, bytes.subarray(i, i + 0x8000)); return btoa(s); }
window.grabFrame = t => { render(t); return b64(new Uint8Array(ctx.getImageData(0, 0, W, H).data.buffer)); };
window.exportWav = async () => b64(toWav(await renderSoundtrack(T)));
window.EVENTS = T.EVENTS;

// ---- approval sheets: one object, 4 angles + close-up, final resolution and palette ----
window.sheetNames = () => Object.keys(mech.sheets || {});
window.grabSheet = (name, i) => {
  const obj = mech.sheets[name]();
  const box = new THREE.Box3().setFromObject(obj), c = box.getCenter(new THREE.Vector3()), r = box.getSize(new THREE.Vector3()).length() / 2;
  const saved = mech.scene, savedUpd = mech.update;
  mech.scene = new THREE.Scene(); mech.scene.add(obj);
  mech.update = () => ({ shell: 0 }); mech.shellAmount = 0;
  const ang = [[0, 12], [90, 12], [180, 12], [270, 12], [35, 25]][i];
  const d = (i === 4 ? 1.25 : 2.6) * r / Math.tan(15 * Math.PI / 180) * 0.5;
  const k = { tx: c.x, ty: c.y, tz: c.z, d, az: ang[0], el: ang[1] };
  ctx.putImageData(bg, 0, 0);
  mech.render(0, k);
  ctx.drawImage(glCanvas, 0, 0);
  const img = ctx.getImageData(0, 0, W, H); quantize(img.data, W, H); mech.post(img.data); ctx.putImageData(img, 0, 0);
  const lab = `${name.toUpperCase()} ${['LADO', 'FRENTE', 'LADO', 'COSTAS', 'CLOSE'][i]}`;
  drawText(ctx, lab, 6, 6, C.cream, 2); drawText(ctx, `${obj.userData.parts ?? countParts(obj)} PARTES`, 6, 26, C.dig, 1);
  mech.scene = saved; mech.update = savedUpd;
  return b64(new Uint8Array(ctx.getImageData(0, 0, W, H).data.buffer));
};
function countParts(o) { let n = 0; o.traverse(x => { if (x.isMesh && !x.userData.isTint) n++; }); return n; }

// ---- real-time preview with audio ----
const btn = document.getElementById('play'), scrub = document.getElementById('scrub'), info = document.getElementById('info');
let ac = null, buf = null, src = null, startAt = 0, offset = 0, playing = false;
if (!location.search.includes('render')) render(0);
if (scrub) { scrub.max = DURATION; scrub.step = 1 / FPS; scrub.oninput = () => { offset = +scrub.value; if (playing) start(); else render(offset); }; }
async function ensureAudio() { if (buf) return; info.textContent = 'sintetizando áudio…'; const s = await renderSoundtrack(T); ac = new AudioContext({ sampleRate: s.sampleRate }); buf = ac.createBuffer(2, s.L.length, s.sampleRate); buf.copyToChannel(s.L, 0); buf.copyToChannel(s.R, 1); info.textContent = ''; }
function start() { if (src) { src.onended = null; src.stop(); } src = ac.createBufferSource(); src.buffer = buf; src.connect(ac.destination); src.start(0, offset); startAt = ac.currentTime - offset; playing = true; btn.textContent = '❚❚'; src.onended = () => { playing = false; offset = 0; btn.textContent = '▶'; }; }
function loop() { if (playing) { const t = ac.currentTime - startAt; render(t); if (scrub) scrub.value = t; } requestAnimationFrame(loop); }
if (btn) { btn.onclick = async () => { await ensureAudio(); if (ac.state === 'suspended') await ac.resume(); if (playing) { offset = ac.currentTime - startAt; src.onended = null; src.stop(); playing = false; btn.textContent = '▶'; } else start(); }; loop(); }
window.ready = true;
