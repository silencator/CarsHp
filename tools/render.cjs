// Run from inside a video folder:
//   node ../tools/render.cjs stills <out_dir> t1 t2 ...
//   node ../tools/render.cjs video out/<name>_4x5_1080p60.mp4 60
// Audio: assets/mix.wav (voice + SFX) if it exists, otherwise assets/voice.mp3.
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');
const fs = require('fs');
const AUDIO = fs.existsSync('assets/mix.wav') ? 'assets/mix.wav' : fs.existsSync('assets/voice.wav') ? 'assets/voice.wav' : 'assets/voice.mp3';
(async () => {
const [mode, out, ...rest] = process.argv.slice(2);
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
const errs = []; page.on('pageerror', e => errs.push(e.message)); page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
await page.goto('file://' + path.resolve('index.html'));
await page.waitForFunction(() => window.ready === true, null, { timeout: 30000 });
if (errs.length) { console.error('PAGE ERRORS:', errs); }
if (mode === 'stills') {
  for (const t of rest.map(Number)) {
    await page.evaluate(t => window.seek(t), t);
    await page.screenshot({ path: `${out}/t_${t.toFixed(2).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 90 });
  }
} else {
  const T0 = Date.now(); const fps = Number(rest[0] || 30), dur = await page.evaluate(() => window.DUR), n = Math.round(dur * fps);
  const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-i', '-', '-i', AUDIO,
    '-c:v', 'libx264', '-preset', 'medium', '-b:v', '20M', '-maxrate', '24M', '-bufsize', '40M', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-af', 'apad', '-t', String(dur), '-movflags', '+faststart', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let f = 0; f < n; f++) {
    await page.evaluate(t => window.seek(t), f / fps);
    const buf = await page.screenshot({ type: 'jpeg', quality: 95 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (f % 150 === 0) console.log(`frame ${f}/${n} ${((Date.now()-T0)/1000).toFixed(0)}s`);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r));
}
console.log(errs.length ? 'errors: ' + errs.length : 'ok');
await browser.close();
})();
