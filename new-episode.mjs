// Cria um episódio novo a partir de um modelo: node new-episode.mjs <nome> [modelo=reel]
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
const ROOT = path.dirname(fileURLToPath(import.meta.url));
const [name, base = 'reel'] = process.argv.slice(2);
if (!name || !/^[a-z0-9-]+$/.test(name)) { console.error('uso: node new-episode.mjs <nome-em-minusculas> [modelo]'); process.exit(1); }
const src = path.join(ROOT, 'episodes', base), dst = path.join(ROOT, 'episodes', name);
if (!fs.existsSync(src)) { console.error('modelo não existe: ' + base); process.exit(1); }
if (fs.existsSync(dst)) { console.error('já existe: ' + dst); process.exit(1); }
fs.mkdirSync(dst, { recursive: true });
for (const f of fs.readdirSync(src)) if (/\.(js|html)$/.test(f) && f !== 'bundle.js') fs.copyFileSync(path.join(src, f), path.join(dst, f));
fs.writeFileSync(path.join(dst, 'storyboard.md'), `# ${name}\n\n## Pergunta\n\n## Gancho (0-3 s)\n\n## Passos da história (1-2 palavras de rótulo cada)\n\n## O número principal\n\n## Fontes e contas\n`);
console.log(`criado episodes/${name} a partir de episodes/${base}. Edite timeline.js e storyboard.md, depois: node render.mjs ${name} --frames 1,10,20`);
