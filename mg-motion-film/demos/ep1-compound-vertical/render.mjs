// usage: node render.mjs stills 0,1,3.5 | node render.mjs frames [workers] [from] [to] | node render.mjs mp4
// frames → out/frames/*.png ; mp4 → out/video.mp4 (needs out/audio.wav, run audio.py first)
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import { execFileSync } from 'node:child_process'; import { createRequire } from 'node:module';
const require = createRequire(import.meta.url); const pw = require('playwright');
const ROOT = path.dirname(new URL(import.meta.url).pathname); const FPS = 30, N = 750, W = 1080, H = 1920;
const srv = http.createServer((q, r) => { const p = path.join(ROOT, decodeURIComponent(new URL(q.url, 'http://x').pathname)); const f = fs.existsSync(p) && fs.statSync(p).isDirectory() ? path.join(p, 'index.html') : p; if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': f.endsWith('.html') ? 'text/html' : f.endsWith('.json') ? 'application/json' : 'application/octet-stream' }); fs.createReadStream(f).pipe(r); });
await new Promise(r => srv.listen(0, '127.0.0.1', r)); const url = `http://127.0.0.1:${srv.address().port}/index.html`;
const browser = await pw.chromium.launch({ args: ['--no-sandbox'] });
async function mkpage() { const pg = await browser.newPage({ viewport: { width: W, height: H } }); pg.on('console', m => { if (m.type() === 'error') console.log('PAGE', m.text()); }); pg.on('pageerror', e => console.log('PAGEERR', e.message)); await pg.goto(url); await pg.waitForFunction('window.__ready === true', null, { timeout: 30000 }); return pg; }
const mode = process.argv[2];
if (mode === 'stills') { fs.mkdirSync(ROOT + '/out/stills', { recursive: true }); const pg = await mkpage(); for (const t of process.argv[3].split(',').map(Number)) { await pg.evaluate(t => window.renderAt(t), t); await pg.locator('#c').screenshot({ path: `${ROOT}/out/stills/t${t.toFixed(2)}.png` }); console.log('still', t); } }
else if (mode === 'frames') { const Wk = +(process.argv[3] || 4), a = +(process.argv[4] || 0), b = +(process.argv[5] || N); fs.mkdirSync(ROOT + '/out/frames', { recursive: true }); let next = a;
  await Promise.all(Array.from({ length: Wk }, async () => { const pg = await mkpage(); while (true) { const i = next++; if (i >= b) break; await pg.evaluate(t => window.renderAt(t), i / FPS); await pg.locator('#c').screenshot({ path: `${ROOT}/out/frames/f${String(i).padStart(4, '0')}.png` }); if (i % 60 === 0) console.log('frame', i); } })); }
else if (mode === 'mp4') {
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', `${ROOT}/out/frames/f%04d.png`, '-i', `${ROOT}/out/audio.wav`, '-map', '0:v', '-map', '1:a', '-t', '25',
    '-vf', 'scale=out_color_matrix=bt709:out_range=tv:flags=lanczos,format=yuv420p', '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-profile:v', 'high', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
    '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-movflags', '+faststart', `${ROOT}/out/video.mp4`], { stdio: 'inherit' }); console.log('→ out/video.mp4'); }
await browser.close(); srv.close();
