// Builds the free executive function worksheets in site/downloads/ (four single worksheets and one pack).
// Run: node scripts/worksheets/executive-function.cjs
const path = require("path");
const { chromium } = require("playwright");
const OUT = path.join(__dirname, "../../site/downloads/");

const css = `
@page { size: A4; margin: 14mm 14mm 16mm; }
* { box-sizing: border-box; }
body { font-family: Verdana, "DejaVu Sans", sans-serif; color:#1f2b33; font-size:10pt; line-height:1.45; margin:0; }
.sheet { break-after: page; }
.sheet:last-child { break-after: auto; }
header { border-bottom:3px solid #2c6a66; padding-bottom:7px; margin-bottom:12px; }
.brand { color:#2c6a66; font-weight:bold; font-size:9pt; letter-spacing:.06em; text-transform:uppercase; }
h1 { font-size:18pt; margin:3px 0; font-weight:600; }
.sub { color:#55626a; margin:0; }
h2 { font-size:12pt; color:#2c6a66; margin:12px 0 5px; }
p { margin:0 0 6px; }
.field { border:1px solid #d6d3c7; border-radius:6px; padding:6px 9px 4px; margin-bottom:8px; break-inside: avoid; }
.field b { display:block; font-size:9.5pt; }
.field .hint { color:#6b767d; font-size:8.5pt; }
.line { border-bottom:1px solid #d6d3c7; height:23px; }
.grid2 { display:grid; grid-template-columns:1fr 1fr; gap:8px; }
table { width:100%; border-collapse:collapse; font-size:8.6pt; }
th, td { border:1px solid #cfccbf; padding:4px 5px; vertical-align:top; text-align:left; }
th { background:#efe7d4; font-weight:bold; }
td { height:66px; }
.zone { border-radius:8px; padding:7px 10px; margin-bottom:9px; break-inside: avoid; border:2px solid; }
.zone h2 { margin:0 0 3px; }
.green { border-color:#4f8a5b; background:#f1f7f1; } .green h2 { color:#3d6f47; }
.amber { border-color:#c7923a; background:#fbf4e6; } .amber h2 { color:#8a5f17; }
.red { border-color:#b5523b; background:#fbefeb; } .red h2 { color:#8f3a27; }
.blue { border-color:#4b6f99; background:#eef3f9; } .blue h2 { color:#38557a; }
.cols { display:grid; grid-template-columns:1fr 1fr; gap:10px; }
.cols .line { height:23px; }
.chips { display:flex; flex-wrap:wrap; gap:4px 6px; margin:4px 0 2px; font-size:8.4pt; }
.chips span { border:1px solid #cfccbf; border-radius:12px; padding:1px 8px 1px 18px; position:relative; background:#fff; }
.chips span::before { content:""; position:absolute; left:6px; top:5px; width:7px; height:7px; border:1.3px solid #b9852c; border-radius:2px; }
.bucket { display:grid; grid-template-columns: 1fr 190px 1fr; gap:10px; align-items:start; }
.note { font-size:8.5pt; color:#55626a; margin-top:8px; border-top:1px solid #e3e0d6; padding-top:6px; }
`;
const extra = `
.prof td { height:auto; padding:5px 6px; }
.prof td.w { height:34px; }
.prof .sk b { display:block; font-size:9pt; }
.prof .sk span { color:#6b767d; font-size:8pt; }
.scale { white-space:nowrap; font-size:8pt; color:#55626a; }
.scale i { display:inline-block; width:11px; height:11px; border:1.3px solid #b9852c; border-radius:3px; margin:0 2px -2px 4px; }
.rt th, .rt td { text-align:center; }
.rt td { height:27px; }
.rt td.step { text-align:left; width:46%; }
.steps td { height:42px; }
.week td { height:76px; }
.small { font-size:8.5pt; color:#55626a; }
`;

const L = (n) => '<div class="line"></div>'.repeat(n);
const head = (title, sub) => `<header><div class="brand">ND Resources · free worksheet</div><h1>${title}</h1><p class="sub">${sub}</p></header>`;
const foot = `<p class="note">From the free guide “Executive functioning in ADHD: children, teens and adults” at neurodivergentresources.co.uk. You may print and copy this sheet for personal, family, school, work or clinical use. It is not a diagnostic or medical tool.</p>`;

const skills = [
  ["Remembering (working memory)", "keeping instructions, plans and ideas in mind"],
  ["Getting started", "beginning tasks without lots of reminders"],
  ["Planning and prioritising", "knowing the steps and what matters most"],
  ["Organising things", "keeping track of belongings, papers and spaces"],
  ["Time", "judging how long things take, being on time"],
  ["Stop and think", "waiting, not acting on the first impulse"],
  ["Managing feelings", "calming down, coping with frustration"],
  ["Flexible thinking", "coping with change, switching tasks"],
  ["Keeping going", "staying with dull tasks, finishing things"],
  ["Checking", "noticing mistakes, knowing how it is going"],
];
const scale = '<span class="scale"><i></i>strength <i></i>OK <i></i>hard</span>';

const sheets = {
  "executive-function-profile": `<section class="sheet">${head("My executive function profile", "Fill this in for yourself, or with your child. Tick how each skill usually is, then write what it looks like and what already helps. Share it with school, work or your clinician.")}
<table class="prof"><thead><tr><th style="width:28%">Skill</th><th style="width:20%">How is it for me?</th><th style="width:26%">What it looks like</th><th style="width:26%">What helps (or might help)</th></tr></thead><tbody>
${skills.map(([s, h]) => `<tr><td class="sk"><b>${s}</b><span>${h}</span></td><td>${scale}</td><td class="w"></td><td class="w"></td></tr>`).join("")}
</tbody></table>
<div class="grid2" style="margin-top:8px"><div class="field"><b>My biggest strengths</b><span class="hint">interests, creativity, energy, kindness, ideas…</span>${L(2)}</div><div class="field"><b>The one thing I would most like help with</b>${L(2)}</div></div>${foot}</section>`,

  "routine-checklist": `<section class="sheet">${head("My routine checklist", "Write the steps of a routine in order, one small step per line. Tick each day. Keep it where the routine happens: by the bed, the door or the bathroom mirror. Add pictures for younger children.")}
${["Morning", "After school or work", "Bedtime"].map((r) => `<h2>${r} <span class="small" style="font-weight:normal">· start time ______ · finish by ______</span></h2>
<table class="rt"><thead><tr><th class="step" style="text-align:left">Step</th><th>Mon</th><th>Tue</th><th>Wed</th><th>Thu</th><th>Fri</th><th>Sat</th><th>Sun</th></tr></thead><tbody>${'<tr><td class="step"></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>'.repeat(6)}</tbody></table>`).join("")}
<p class="small" style="margin-top:6px">Tip: use a visual timer for each step, and a small reward for finishing the whole routine.</p>${foot}</section>`,

  "break-it-down-planner": `<section class="sheet">${head("Break it down planner", "Big tasks feel impossible when they are one big lump. Split the task into small steps. Make the first step tiny. Guess how long each step will take, then write how long it really took. Over time your guesses get better.")}
<div class="grid2"><div class="field"><b>The big task</b>${L(1)}</div><div class="field"><b>Deadline</b><span class="hint">and when I need to start, working backwards</span>${L(1)}</div></div>
<table class="steps"><thead><tr><th style="width:5%">#</th><th style="width:43%">Small step (start with a verb: open, find, write, ask…)</th><th style="width:14%">Do it on</th><th style="width:12%">Time guess</th><th style="width:12%">Real time</th><th style="width:14%">Done ✓</th></tr></thead>
<tbody>${Array.from({ length: 10 }, (_, i) => `<tr><td>${i + 1}</td><td></td><td></td><td></td><td></td><td></td></tr>`).join("")}</tbody></table>
<div class="grid2" style="margin-top:8px"><div class="field"><b>What might get in the way?</b>${L(2)}</div><div class="field"><b>What will help? (timer, body double, music, reward)</b>${L(2)}</div></div>${foot}</section>`,

  "weekly-plan": `<section class="sheet">${head("My week on one page", "A five-minute plan at the start of each week. Fill in the fixed things first, then deadlines, then choose just three things that matter most.")}
<div class="grid2"><div class="field"><b>Week starting</b>${L(1)}</div><div class="field"><b>My top three this week</b>${L(3)}</div></div>
<table class="week"><thead><tr><th style="width:12%"></th><th style="width:30%">Fixed things (school, work, appointments, clubs)</th><th style="width:30%">To do or deadlines</th><th style="width:28%">Remember to take or prepare</th></tr></thead>
<tbody>${["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"].map((d) => `<tr><th scope="row">${d}</th><td></td><td></td><td></td></tr>`).join("")}</tbody></table>
<div class="grid2" style="margin-top:8px"><div class="field"><b>Things coming up in the next few weeks</b>${L(2)}</div><div class="field"><b>Something to look forward to</b>${L(2)}</div></div>${foot}</section>`,
};

const titles = {
  "executive-function-profile": "My executive function profile",
  "routine-checklist": "My routine checklist",
  "break-it-down-planner": "Break it down planner",
  "weekly-plan": "My week on one page",
};

const page = (title, body) => `<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><title>${title}</title><style>${css}${extra}</style></head><body>${body}</body></html>`;

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  const make = async (file, title, body) => {
    await p.setContent(page(title, body), { waitUntil: "load" });
    await p.pdf({ path: OUT + file, format: "A4", printBackground: true, preferCSSPageSize: true });
    console.log("wrote", file);
  };
  for (const [id, body] of Object.entries(sheets)) await make(`${id}.pdf`, titles[id], body);
  await make("executive-function-worksheets-pack.pdf", "Executive function worksheets pack", Object.values(sheets).join(""));
  await b.close();
})();
