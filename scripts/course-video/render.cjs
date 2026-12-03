// Render one training course module video: frames from animation.html + the ElevenLabs voiceover -> MP4 + poster.
// Usage: node render.cjs <course-id> <module> <work_dir> [--stills t1,t2,...]
// work_dir must hold timing.json + captions.vtt (from timing.py) and voice.mp3.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [cid, mod, work] = process.argv.slice(2);
const stillsArg = process.argv.indexOf('--stills');
const FPS = 24, ROOT = path.resolve(__dirname, '../..');
(async () => {
  const T = JSON.parse(fs.readFileSync(path.join(work, 'timing.json'), 'utf8'));
  T.courseTitle = require(path.join(ROOT, 'courses', cid + '.cjs')).title;
  T.art = {};
  for (const d of T.data) if (d.art) T.art[d.art] = 'data:image/svg+xml;base64,' + fs.readFileSync(path.join(ROOT, 'site/images/illustrations', d.art)).toString('base64');
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.join(__dirname, 'animation.html'));
  await page.evaluate(() => document.fonts.load('700 20px Lexend').then(() => document.fonts.load('400 20px "Atkinson Hyperlegible"')).then(() => document.fonts.load('700 20px "Atkinson Hyperlegible"')));
  await page.evaluate(t => window.setup(t), T);
  await page.evaluate(() => Promise.all([...document.images].map(i => i.decode().catch(() => {}))));
  const stage = await page.$('#stage');
  const shot = async (t, file) => { await page.evaluate(x => window.render(x), t); await stage.screenshot({ path: file, type: 'jpeg', quality: 92 }); };
  if (stillsArg > -1) {
    for (const t of process.argv[stillsArg + 1].split(',').map(Number)) await shot(t, path.join(work, `still-${t}.jpg`));
    await browser.close(); return;
  }
  const fdir = path.join(work, 'frames'); fs.rmSync(fdir, { recursive: true, force: true }); fs.mkdirSync(fdir);
  const n = Math.ceil(T.duration * FPS);
  for (let i = 0; i < n; i++) await shot(i / FPS, path.join(fdir, String(i).padStart(5, '0') + '.jpg'));
  await shot(Math.min(T.scenes[0].until - .5, 4), path.join(work, 'poster.jpg'));
  await browser.close();
  const out = path.join(work, `${cid}-module-${mod}.mp4`);
  execFileSync('ffmpeg', ['-y', '-hide_banner', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(fdir, '%05d.jpg'), '-i', path.join(work, 'voice.mp3'),
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '24', '-tune', 'animation', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '96k', '-ar', '48000', '-af', 'loudnorm=I=-16:TP=-1.5',
    '-movflags', '+faststart', '-shortest', out], { stdio: 'inherit' });
  fs.rmSync(fdir, { recursive: true, force: true });
  console.log('done', out, n, 'frames');
})();
