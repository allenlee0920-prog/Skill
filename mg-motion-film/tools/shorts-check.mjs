#!/usr/bin/env node
// 短影音規格檢查：node tools/shorts-check.mjs video.mp4 [--max 60]
import { spawnSync } from 'node:child_process';
const f = process.argv[2];
const mi = process.argv.indexOf('--max');
const max = mi > 0 ? +process.argv[mi + 1] : 60;
if (!f) { console.error('usage: shorts-check.mjs video.mp4 [--max 60]'); process.exit(1); }
const run = (c, a) => { const r = spawnSync(c, a, { encoding: 'utf8', maxBuffer: 1 << 28 }); return (r.stdout || '') + (r.stderr || ''); };
const pj = JSON.parse(run('ffprobe', ['-v', 'error', '-show_streams', '-show_format', '-of', 'json', f]));
const v = pj.streams.find((s) => s.codec_type === 'video'), a = pj.streams.find((s) => s.codec_type === 'audio');
const dur = +pj.format.duration;
const res = [];
const chk = (name, ok, info) => res.push({ name, ok, info });
chk('直式 9:16', v && v.height / v.width > 1.7 && v.height / v.width < 1.8, `${v.width}x${v.height}`);
chk('解析度 ≥ 1080 寬', v.width >= 1080, v.width);
chk(`長度 ≤ ${max}s`, dur <= max, dur.toFixed(2) + 's');
chk('有音訊', !!a, a ? a.codec_name : '無');
if (a) {
  const l = run('ffmpeg', ['-hide_banner', '-nostats', '-i', f, '-af', 'ebur128=peak=true', '-f', 'null', '-']);
  const i = [...l.matchAll(/I:\s+(-?[\d.]+) LUFS/g)].pop(), p = [...l.matchAll(/Peak:\s+(-?[\d.]+) dBFS/g)].pop();
  chk('響度 −14±1 LUFS', i && Math.abs(+i[1] + 14) <= 1, i ? i[1] : '?');
  chk('true peak ≤ −1 dBTP', p && +p[1] <= -1, p ? p[1] : '?');
}
const bd = run('ffmpeg', ['-hide_banner', '-i', f, '-vf', 'blackdetect=d=0.1:pix_th=0.1', '-an', '-f', 'null', '-']);
const blacks = [...bd.matchAll(/black_start:([\d.]+) black_end:([\d.]+)/g)].map((m) => [+m[1], +m[2]]);
chk('開頭 0–1 秒無黑幀（鉤子）', !blacks.some(([s]) => s < 1), blacks.length ? JSON.stringify(blacks) : '無黑幀');
const fd = run('ffmpeg', ['-hide_banner', '-i', f, '-t', '3', '-vf', 'freezedetect=n=0.003:d=1.5', '-an', '-f', 'null', '-']);
chk('前 3 秒無靜止 ≥1.5s', !/freeze_start/.test(fd), /freeze_start/.test(fd) ? '有靜止' : 'ok');
let bad = 0;
for (const r of res) { console.log(`${r.ok ? '✅' : '❌'} ${r.name}  ${r.info}`); if (!r.ok) bad++; }
console.log(bad ? `\n${bad} 項未通過` : '\n全部通過');
process.exit(bad ? 1 : 0);
