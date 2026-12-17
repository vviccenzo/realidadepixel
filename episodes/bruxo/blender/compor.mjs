// Junta os quadros do Blender com os textos do motor e o áudio: paleta fixa por cena (não cintila), pontilhado leve e ampliação 2x.
//   node episodes/bruxo/blender/compor.mjs <pasta> <saida.mp4> [cena]   (quadro ímpar que falte repete o anterior: render a 15 por segundo)
import { spawnSync } from 'node:child_process'; import fs from 'node:fs'; import path from 'node:path'; import ffmpeg from 'ffmpeg-static';
const [pasta, saida, cena] = process.argv.slice(2), Q = JSON.parse(fs.readFileSync(path.join(pasta, 'quadros.json'))).filter(q => !cena || q.S === cena), nome = f => String(f).padStart(5, '0') + '.png', q = f => path.join(pasta, 'q', nome(f)), n = f => fs.existsSync(q(f)) ? q(f) : q(f - f % 2);
const ff = a => { const r = spawnSync(ffmpeg, ['-loglevel', 'error', '-y', ...a], { stdio: 'inherit' }); if (r.status) throw new Error('ffmpeg ' + r.status); };
const falta = Q.filter(q => q.S !== 'watt' && !fs.existsSync(n(q.f))).map(q => q.f); if (falta.length) throw new Error('faltam ' + falta.length + ' quadros: ' + falta.slice(0, 10));
const seqDir = path.join(pasta, 'seq'), partes = []; fs.rmSync(seqDir, { recursive: true, force: true }); fs.mkdirSync(seqDir);
for (const { S, f } of Q) if (S !== 'watt') fs.linkSync(n(f), path.join(seqDir, nome(f)));
for (let a = 0; a < Q.length;) {
  let b = a; while (b < Q.length && Q[b].S === Q[a].S) b++;
  const S = Q[a].S, arq = path.join(pasta, `parte_${S}.mp4`), x264 = ['-r', '30', '-c:v', 'libx264', '-crf', '14', '-preset', 'veryfast', '-pix_fmt', 'yuv420p'], camada = `trim=start_frame=${Q[a].f}:end_frame=${Q[b - 1].f + 1},setpts=PTS-STARTPTS,scale=1080:1920:flags=neighbor`;
  if (S === 'watt') ff(['-i', path.join(pasta, 'camada2d.mov'), '-vf', camada + ',format=yuv420p', ...x264, arq]);
  else {
    const seq = ['-framerate', '30', '-start_number', String(Q[a].f), '-i', path.join(seqDir, '%05d.png')], pal = path.join(pasta, `paleta_${S}.png`);
    ff([...seq, '-frames:v', '1', '-vf', `trim=end_frame=${b - a},select='not(mod(n\\,5))',eq=saturation=1.15:contrast=1.06,palettegen=max_colors=128:stats_mode=full:reserve_transparent=0`, '-update', '1', pal]);
    ff([...seq, '-i', pal, '-i', path.join(pasta, 'camada2d.mov'), '-filter_complex', `[0:v]trim=end_frame=${b - a},eq=saturation=1.15:contrast=1.06[v];[v][1:v]paletteuse=dither=bayer:bayer_scale=3,scale=1080:1920:flags=neighbor,format=rgba[c];[2:v]${camada}[t];[c][t]overlay=format=auto:eof_action=pass,format=yuv420p[o]`, '-map', '[o]', '-frames:v', String(b - a), ...x264, arq]);
  }
  partes.push(`file '${path.resolve(arq).replaceAll('\\', '/')}'`); a = b;
}
fs.writeFileSync(path.join(pasta, 'partes.txt'), partes.join('\n'));
ff(['-f', 'concat', '-safe', '0', '-i', path.join(pasta, 'partes.txt'), '-ss', String(Q[0].f / 30), '-i', 'episodes/bruxo/soundtrack.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '19', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-af', 'aresample=192000,alimiter=limit=0.78:level=false:attack=1:release=50,aresample=48000', '-c:a', 'aac', '-b:a', '192k', '-t', String(Q.length / 30), '-movflags', '+faststart', saida]);
