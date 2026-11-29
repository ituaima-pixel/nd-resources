// Builds the free meltdown worksheets in site/downloads/ (four single worksheets and one pack).
// Run: node scripts/worksheets/meltdowns.cjs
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

const L = (n) => '<div class="line"></div>'.repeat(n);
const head = (title, sub) => `<header><div class="brand">ND Resources · free worksheet</div><h1>${title}</h1><p class="sub">${sub}</p></header>`;
const foot = `<p class="note">From the free guide “Meltdowns in autism, ADHD and neurodivergence” at neurodivergentresources.co.uk. You may print and copy this sheet for personal, family, school or clinical use. It is not a diagnostic or medical tool.</p>`;

const sheets = {
  "meltdown-triggers-diary": `<section class="sheet">${head("Meltdown and shutdown diary", "Fill in a row after things have calmed down, not during. After 2 to 4 weeks, look for patterns: times of day, places, demands, sensory load, sleep or food.")}
<table><thead><tr><th style="width:11%">Date and time</th><th style="width:17%">Where, and what was happening before?</th><th style="width:15%">How full was the day already? (sleep, food, school, changes)</th><th style="width:15%">Early signs we noticed</th><th style="width:14%">What happened</th><th style="width:14%">What helped (or made it worse)</th><th style="width:14%">How long to feel OK again?</th></tr></thead>
<tbody>${"<tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>".repeat(9)}</tbody></table>
<h2>Patterns I notice</h2>${L(4)}${foot}</section>`,

  "early-warning-signs": `<section class="sheet">${head("My early warning signs", "Everyone’s signs are different. Fill this in together when things are calm. Write what you notice, and what helps at each stage. Share it with people who support you.")}
<div class="zone green"><h2>Green: calm and OK</h2><div class="cols"><div><b>What I look and feel like</b>${L(3)}</div><div><b>What keeps me here</b>${L(3)}</div></div></div>
<div class="zone amber"><h2>Amber: getting full (the “rumble” stage)</h2><div class="chips"><span>pacing or more stimming</span><span>going quiet</span><span>louder voice</span><span>covering ears</span><span>repeating questions</span><span>snapping</span><span>hot or red face</span><span>tummy ache</span><span>can’t answer</span><span>wanting to leave</span></div><div class="cols"><div><b>What I notice in me</b>${L(3)}</div><div><b>What helps now (fewer words, less noise, a break)</b>${L(3)}</div></div></div>
<div class="zone red"><h2>Red: meltdown or shutdown</h2><div class="cols"><div><b>What it looks like for me</b>${L(3)}</div><div><b>What other people should do (and not do)</b>${L(3)}</div></div></div>
<div class="zone blue"><h2>Afterwards: recovery</h2><div class="cols"><div><b>How I feel after</b>${L(2)}</div><div><b>What helps me recover</b>${L(2)}</div></div></div>${foot}</section>`,

  "calm-plan": `<section class="sheet">${head("My calm plan", "A plan for difficult moments, written when calm. Keep a copy at home, in a school bag and on your phone.")}
<div class="grid2">
<div class="field"><b>My name</b>${L(1)}</div><div class="field"><b>Date written / review date</b>${L(1)}</div>
<div class="field"><b>Things that fill up my stress bucket</b><span class="hint">noise, changes, demands, crowds, being hungry or tired…</span>${L(4)}</div>
<div class="field"><b>Things that empty it</b><span class="hint">special interests, movement, time alone, pets, music…</span>${L(4)}</div>
<div class="field"><b>My safe calm place</b><span class="hint">at home, at school or work, when out</span>${L(3)}</div>
<div class="field"><b>My calm kit</b><span class="hint">ear defenders, sunglasses, fidget, hoodie, drink, snack, comfort item</span>${L(3)}</div>
<div class="field"><b>How I can tell people I need a break</b><span class="hint">a word, a card, a hand signal, a text</span>${L(3)}</div>
<div class="field"><b>People who help me</b><span class="hint">who, and how to reach them</span>${L(3)}</div>
<div class="field"><b>When I am overwhelmed, please…</b><span class="hint">e.g. use few words, give me space, stay nearby</span>${L(4)}</div>
<div class="field"><b>Please do not…</b><span class="hint">e.g. touch me, ask lots of questions, crowd me</span>${L(4)}</div>
</div>
<div class="field"><b>After a meltdown or shutdown, I need…</b><span class="hint">quiet time, food, sleep, reassurance that I am not in trouble, talking later (or not at all)</span>${L(3)}</div>${foot}</section>`,

  "stress-bucket": `<section class="sheet">${head("My stress bucket", "Each day, small things pour into the bucket. If it overflows, a meltdown or shutdown can happen, even over something small. The aim is to pour in less and let more out.")}
<div class="bucket">
<div><h2>What pours in</h2><div class="chips"><span>noise</span><span>bright lights</span><span>smells</span><span>clothes or labels</span><span>changes to plans</span><span>transitions</span><span>demands and questions</span><span>waiting</span><span>masking all day</span><span>social time</span><span>being hungry</span><span>poor sleep</span><span>pain or illness</span><span>periods or hormones</span><span>feeling misunderstood</span><span>schoolwork or work</span></div><b>My own:</b>${L(9)}</div>
<svg viewBox="0 0 190 230" width="190" height="260" role="img" aria-label="A bucket with water, a tap pouring in and taps letting water out"><path d="M70 6v26" stroke="#4b6f99" stroke-width="5" stroke-linecap="round" stroke-dasharray="2 9"/><rect x="40" y="0" width="60" height="12" rx="4" fill="#55626a"/><path d="M20 40h150l-18 170H38z" fill="#fffefa" stroke="#1f2b33" stroke-width="3"/><path d="M27 100h136l-11 110H38z" fill="#b8cde3"/><path d="M27 100q22-8 45 0t45 0 46 0" fill="none" stroke="#4b6f99" stroke-width="2"/><path d="M32 70h126" stroke="#b5523b" stroke-width="2" stroke-dasharray="6 5"/><text x="95" y="64" text-anchor="middle" font-size="9" fill="#8f3a27">overflow line</text><rect x="150" y="170" width="30" height="10" rx="3" fill="#55626a"/><path d="M178 182v20" stroke="#4b6f99" stroke-width="4" stroke-linecap="round" stroke-dasharray="2 7"/><rect x="2" y="140" width="30" height="10" rx="3" fill="#55626a"/><path d="M6 152v20" stroke="#4b6f99" stroke-width="4" stroke-linecap="round" stroke-dasharray="2 7"/></svg>
<div><h2>What lets it out</h2><div class="chips"><span>quiet time alone</span><span>special interests</span><span>movement or exercise</span><span>stimming</span><span>deep pressure</span><span>being outdoors</span><span>music or headphones</span><span>pets</span><span>a favourite show</span><span>time with safe people</span><span>fewer demands</span><span>food and drink</span><span>sleep</span><span>no need to mask</span></div><b>My own:</b>${L(9)}</div>
</div>
<div class="grid2" style="margin-top:8px"><div class="field"><b>One thing I can pour in less of this week</b>${L(2)}</div><div class="field"><b>One way to let more out each day</b>${L(2)}</div></div>${foot}</section>`,
};

const titles = {
  "meltdown-triggers-diary": "Meltdown and shutdown diary",
  "early-warning-signs": "My early warning signs",
  "calm-plan": "My calm plan",
  "stress-bucket": "My stress bucket",
};

const page = (title, body) => `<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><title>${title}</title><style>${css}</style></head><body>${body}</body></html>`;

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  const make = async (file, title, body) => {
    await p.setContent(page(title, body), { waitUntil: "load" });
    await p.pdf({ path: OUT + file, format: "A4", printBackground: true, preferCSSPageSize: true });
    console.log("wrote", file);
  };
  for (const [id, body] of Object.entries(sheets)) await make(`${id}.pdf`, titles[id], body);
  await make("meltdown-worksheets-pack.pdf", "Meltdown worksheets pack", Object.values(sheets).join(""));
  await b.close();
})();
