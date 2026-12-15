import { chromium } from 'playwright';
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 900, height: 900 } });
const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => m.type() === 'error' && errs.push(m.text()));
await p.goto('file:///home/claude/roteiro-fisica/index.html'); await p.waitForTimeout(1500);
await p.screenshot({ path: '/tmp/rf.png', fullPage: true }); console.log('errors', errs); await b.close();
