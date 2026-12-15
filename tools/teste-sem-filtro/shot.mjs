import { createRequire } from 'module'; import fs from 'fs'; const require = createRequire(import.meta.url);
let pw; try { pw = require('playwright'); } catch { pw = require('/opt/npm-tools/node_modules/playwright'); }
const b = await pw.chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const p = await b.newPage(); p.on('pageerror', e => console.error('ERR', e.message)); p.on('console', m => m.type() === 'error' && console.error(m.text()));
await p.goto('file://' + process.cwd() + '/index.html'); await p.waitForFunction(() => window.ready === true);
for (const t of process.argv.slice(2)) { const d = await p.evaluate(tt => window.renderSmooth(+tt), t); fs.writeFileSync(`s_${t}.jpg`, Buffer.from(d.split(',')[1], 'base64')); console.log('ok', t); }
await b.close();
