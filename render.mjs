// Offline renderer: headless Chromium seeks every frame, ffmpeg upscales 4x nearest-neighbour and encodes.
// usage: node render.mjs <video>                 -> videos/<video>/out.mp4 (+ soundtrack.wav)
//        node render.mjs <video> --stills        -> one still per second, 1080x1920
//        node render.mjs <video> --frames 1.5,20 -> stills of given times
import { createRequire } from 'module';
import { spawn } from 'child_process';
import fs from 'fs';
import path from 'path';
import { fileURLToPath, pathToFileURL } from 'url';
import { buildSync } from 'esbuild';
import ffmpegPath from 'ffmpeg-static';

const require = createRequire(import.meta.url);
let pw;
try { pw = require('playwright'); } catch { pw = require('/opt/npm-tools/node_modules/playwright'); }
const ROOT = path.dirname(fileURLToPath(import.meta.url));
const [VIDEO, ...args] = process.argv.slice(2);
const DIR = path.join(ROOT, 'episodes', VIDEO);
if (process.env.CUT) globalThis.__CUT__ = +process.env.CUT;   // episode cut length (e.g. 90 or 120), read by timeline.js
const T = (await import(pathToFileURL(path.join(DIR, 'timeline.js')).href)).default;
const FPS = 30, W = 360, H = 640, ST = T.STRETCH || 1, DURATION = T.DURATION * ST;
const CHAPTERS = T.CHAPTERS.map(c => [c.t0 * ST, c.t1 * ST]);

buildSync({ entryPoints: ['common/main.js'], bundle: true, format: 'iife', alias: { '@ep': `./episodes/${VIDEO}` }, outfile: `episodes/${VIDEO}/bundle.js`, logLevel: 'warning', absWorkingDir: ROOT, define: process.env.CUT ? { 'globalThis.__CUT__': String(+process.env.CUT) } : {} });
if (!fs.existsSync(path.join(DIR, 'index.html'))) fs.copyFileSync(path.join(ROOT, 'common', 'index.html'), path.join(DIR, 'index.html'));

const browser = await pw.chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--autoplay-policy=no-user-gesture-required'] });
const page = await browser.newPage({ viewport: { width: 400, height: 700 } });
page.on('console', m => { if (m.type() === 'error') console.error('[page]', m.text()); });
page.on('pageerror', e => { console.error('[pageerror]', e.message); process.exit(1); });
await page.goto(pathToFileURL(path.join(DIR, 'index.html')).href + '?render');
await page.waitForFunction(() => window.ready === true);

const ff = (a, input) => new Promise((res, rej) => {
  const p = spawn(ffmpegPath || 'ffmpeg', ['-hide_banner', '-loglevel', 'error', '-y', ...a], { stdio: [input ? 'pipe' : 'ignore', 'inherit', 'inherit'] });
  p.on('exit', c => (c === 0 ? res() : rej(new Error('ffmpeg exit ' + c))));
  if (input) input(p.stdin);
});
const UPSCALE = ['-vf', 'scale=1080:1920:flags=neighbor'];
const rawIn = ['-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', `${W}x${H}`];

async function still(t, file) {
  const b = Buffer.from(await page.evaluate(tt => window.grabFrame(tt), t), 'base64');
  await ff(['-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', `${W}x${H}`, '-i', '-', ...UPSCALE, '-frames:v', '1', file], s => { s.end(b); });
}

if (args[0] === '--sheets') {
  fs.mkdirSync(path.join(DIR, 'assets'), { recursive: true });
  const names = args[1] ? args[1].split(',') : await page.evaluate(() => window.sheetNames());
  for (const n of names) {
    const tiles = [];
    for (let i = 0; i < 5; i++) tiles.push(Buffer.from(await page.evaluate(([a, b]) => window.grabSheet(a, b), [n, i]), 'base64'));
    await ff([...rawIn, '-i', '-', '-vf', `tile=5x1,scale=${W * 5 * 3}:${H * 3}:flags=neighbor`, '-frames:v', '1', path.join(DIR, 'assets', `sheet_${n}.png`)], s => { s.end(Buffer.concat(tiles)); });
    console.log('sheet', n);
  }
  await browser.close(); process.exit(0);
}
if (args[0] === '--stills' || args[0] === '--frames') {
  fs.rmSync(path.join(DIR, 'stills'), { recursive: true, force: true });
  fs.mkdirSync(path.join(DIR, 'stills'), { recursive: true });
  const times = args[0] === '--stills' ? Array.from({ length: DURATION }, (_, i) => i + 0.5) : args[1].split(',').map(Number);
  for (const t of times) await still(t, path.join(DIR, 'stills', `s${String(t).replace('.', '_').padStart(4, '0')}.png`));
  console.log('stills:', times.length);
  await browser.close();
  process.exit(0);
}

// ---- audio ----
const t0 = Date.now();
fs.writeFileSync(path.join(DIR, 'soundtrack.wav'), Buffer.from(await page.evaluate(() => window.exportWav()), 'base64'));
console.log('soundtrack.wav', ((Date.now() - t0) / 1000).toFixed(1) + 's');

// ---- video, one encoded file per chapter ----
const parts = [];
fs.mkdirSync(path.join(DIR, 'parts'), { recursive: true });
for (const [a, b] of CHAPTERS) {
  const name = path.join(DIR, 'parts', `ch_${String(a).padStart(2, '0')}.mp4`), tmp = name.replace('.mp4', '.tmp.mp4');
  const f0 = Math.round(a * FPS), f1 = Math.round(b * FPS), ts = Date.now();
  await ff(['-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', `${W}x${H}`, '-r', String(FPS), '-i', '-',
    '-vf', 'scale=1080:1920:flags=neighbor:out_color_matrix=bt709,format=yuv420p',
    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', '-g', '60',
    '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
    '-fflags', '+bitexact', '-flags:v', '+bitexact', '-map_metadata', '-1', tmp], async stdin => {
    for (let f = f0; f < f1; f++) {
      const buf = Buffer.from(await page.evaluate(tt => window.grabFrame(tt), f / FPS), 'base64');
      if (!stdin.write(buf)) await new Promise(r => stdin.once('drain', r));
    }
    stdin.end();
  });
  fs.renameSync(tmp, name);
  parts.push(name);
  console.log(path.basename(name), f1 - f0, 'frames', ((Date.now() - ts) / 1000).toFixed(1) + 's');
}
await browser.close();

fs.writeFileSync(path.join(DIR, 'parts', 'list.txt'), parts.map(p => `file '${p.replaceAll('\\', '/')}'`).join('\n'));
await ff(['-f', 'concat', '-safe', '0', '-i', path.join(DIR, 'parts', 'list.txt'), '-c', 'copy', '-fflags', '+bitexact', '-map_metadata', '-1', path.join(DIR, 'parts', 'video.mp4')]);
await ff(['-i', path.join(DIR, 'parts', 'video.mp4'), '-i', path.join(DIR, 'soundtrack.wav'), '-map', '0:v', '-map', '1:a',
  '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-fflags', '+bitexact', '-flags:a', '+bitexact',
  '-map_metadata', '-1', path.join(DIR, 'out.tmp.mp4')]);
fs.renameSync(path.join(DIR, 'out.tmp.mp4'), path.join(DIR, 'out.mp4'));
console.log('out.mp4 done in', ((Date.now() - t0) / 1000).toFixed(0) + 's');
