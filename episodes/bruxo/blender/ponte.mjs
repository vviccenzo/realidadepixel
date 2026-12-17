// Ponte motor <-> Blender.
//   node episodes/bruxo/blender/ponte.mjs exportar 3.6 <pasta>               -> <pasta>/cena.glb e atual.png
//   node episodes/bruxo/blender/ponte.mjs filtrar 3.6 <pasta> <render.png> <profundidade.png>   -> <pasta>/blender_pixel.png
//   node episodes/bruxo/blender/ponte.mjs video 0 <pasta>                    -> <pasta>/mundo.glb, quadros.json e camada2d.mov (o vídeo inteiro)
import fs from 'fs'; import path from 'path'; import { spawn, spawnSync } from 'child_process'; import { fileURLToPath, pathToFileURL } from 'url';
import { buildSync } from 'esbuild'; import ffmpeg from 'ffmpeg-static'; import { chromium } from 'playwright';
const DIR = path.dirname(fileURLToPath(import.meta.url)), ROOT = path.join(DIR, '../../..'), [modo, t, pasta, png, prof] = process.argv.slice(2);
if (!['exportar', 'filtrar', 'video'].includes(modo) || !Number.isFinite(+t) || !pasta || (modo === 'filtrar' && !prof)) { console.error('uso: ponte.mjs exportar|filtrar|video <segundos> <pasta> [render.png profundidade.png]'); process.exit(1); }
fs.mkdirSync(pasta, { recursive: true });
buildSync({ entryPoints: [path.join(DIR, 'pagina.js')], bundle: true, format: 'iife', alias: { '@ep': './episodes/bruxo' }, absWorkingDir: ROOT, outfile: path.join(pasta, 'bundle.js'), logLevel: 'warning' });
fs.writeFileSync(path.join(pasta, 'index.html'), '<canvas id="screen"></canvas><script src="bundle.js"></script>');
const salvar = (b, f) => { const r = spawnSync(ffmpeg, ['-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', '360x640', '-i', '-', '-vf', 'scale=1080:1920:flags=neighbor', '-frames:v', '1', path.join(pasta, f)], { input: Buffer.from(b, 'base64') }); if (r.status) throw new Error(String(r.stderr)); };
const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
try {
  const p = await b.newPage(); p.on('pageerror', e => console.error('[página]', e.message));
  await p.goto(pathToFileURL(path.resolve(pasta, 'index.html')).href + '?render'); await p.waitForFunction(() => window.ready === true && window.filtrar);
  if (modo === 'exportar') { fs.writeFileSync(path.join(pasta, 'cena.glb'), Buffer.from(await p.evaluate(x => window.exportar(x), +t), 'base64')); salvar(await p.evaluate(x => window.grabFrame(x), +t), 'atual.png'); }
  else if (modo === 'video') {
    const N = Math.round((await import(pathToFileURL(path.join(DIR, '../timeline.js')).href)).DURATION * 30), partes = [];
    fs.writeFileSync(path.join(pasta, 'mundo.glb'), Buffer.from(await p.evaluate(() => window.geometria()), 'base64'));
    for (let f = 0; f < N; f += 100) partes.push(...JSON.parse(await p.evaluate(([a, z]) => window.quadros(a, z), [f, Math.min(N, f + 100)])));
    fs.writeFileSync(path.join(pasta, 'quadros.json'), JSON.stringify(partes));
    const ff = spawn(ffmpeg, ['-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', '360x640', '-r', '30', '-i', '-', '-c:v', 'qtrle', path.join(pasta, 'camada2d.mov')], { stdio: ['pipe', 'inherit', 'inherit'] }), fim = new Promise((ok, erro) => ff.on('exit', c => c ? erro(new Error('ffmpeg ' + c)) : ok()));
    for (let f = 0; f < N; f++) { const q = Buffer.from(await p.evaluate(x => window.camada2d(x), f / 30), 'base64'); if (!ff.stdin.write(q)) await new Promise(r => ff.stdin.once('drain', r)); }
    ff.stdin.end(); await fim; console.log(N, 'quadros');
  }
  else salvar(await p.evaluate(([x, i, z]) => window.filtrar(x, i, z), [+t, fs.readFileSync(png).toString('base64'), fs.readFileSync(prof).toString('base64')]), 'blender_pixel.png');
} finally { await b.close(); }
