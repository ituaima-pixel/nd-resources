// Render the Autistic girls and women video: frames from animation.html + voice from voice.py -> MP4.
// Usage: node render.cjs <work_dir> <fonts_dir> [--stills t1,t2,...]
// work_dir must hold timing.json and voice.wav (from voice.py). fonts_dir holds the Lexend and
// Atkinson Hyperlegible woff2 files (npm @fontsource/lexend, @fontsource/atkinson-hyperlegible).
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [work, fonts] = process.argv.slice(2);
const stillsArg = process.argv.indexOf('--stills');
const FPS = 24;
(async () => {
  const T = JSON.parse(fs.readFileSync(path.join(work, 'timing.json'), 'utf8'));
  const font = (fam, w, f) => `@font-face{font-family:"${fam}";font-weight:${w};src:url(data:font/woff2;base64,${fs.readFileSync(path.join(fonts, f)).toString('base64')}) format("woff2")}`;
  const css = font('Lexend', 700, 'lexend-latin-700-normal.woff2') + font('Lexend', 400, 'lexend-latin-400-normal.woff2') +
    font('Atkinson Hyperlegible', 400, 'atkinson-hyperlegible-latin-400-normal.woff2') + font('Atkinson Hyperlegible', 700, 'atkinson-hyperlegible-latin-700-normal.woff2');
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.join(__dirname, 'animation.html'));
  await page.addStyleTag({ content: css });
  await page.evaluate(() => document.fonts.ready);
  await page.evaluate(t => window.setup(t), T);
  const stage = await page.$('#stage');
  if (stillsArg > -1) {
    for (const t of process.argv[stillsArg + 1].split(',').map(Number)) {
      await page.evaluate(x => window.render(x), t);
      await stage.screenshot({ path: path.join(work, `still-${t}.png`) });
    }
    await browser.close(); return;
  }
  const fdir = path.join(work, 'frames'); fs.rmSync(fdir, { recursive: true, force: true }); fs.mkdirSync(fdir);
  const n = Math.ceil(T.duration * FPS);
  for (let i = 0; i < n; i++) {
    await page.evaluate(x => window.render(x), i / FPS);
    await stage.screenshot({ path: path.join(fdir, String(i).padStart(5, '0') + '.png') });
  }
  // poster frame: title card
  await page.evaluate(x => window.render(x), 6.5);
  await stage.screenshot({ path: path.join(work, 'poster.png') });
  await browser.close();
  execFileSync('ffmpeg', ['-y', '-hide_banner', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(fdir, '%05d.png'), '-i', path.join(work, 'voice.wav'),
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '23', '-tune', 'animation', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '96k', '-ar', '48000', '-af', 'loudnorm=I=-16:TP=-1.5',
    '-movflags', '+faststart', '-shortest', path.join(work, 'autistic-girls-and-women.mp4')], { stdio: 'inherit' });
  console.log('done', n, 'frames');
})();
