// Writes the ElevenLabs voiceover text for each module of a course: lines separated by pauses,
// so split_voice.py can cut one recording into one clip per line.
// Usage: node scripts/course-video/prompts.cjs <course-id> <out_dir>
const fs = require('fs'), path = require('path');
const [id, out] = process.argv.slice(2);
const v = require(path.resolve(__dirname, '../../courses/video', id + '.json'));
fs.mkdirSync(out, { recursive: true });
for (const m of v.modules) {
  const txt = m.scenes.map((s) => s.lines.map((l) => l.say || l.text).join(' <break time="0.9s" /> ')).join(' <break time="1.5s" /> ');
  fs.writeFileSync(path.join(out, `${id}-module-${m.module}.txt`), txt + '\n');
  console.log(m.module, txt.length);
}
