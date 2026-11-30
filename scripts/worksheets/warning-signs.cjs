// Builds the free meltdown warning signs worksheets in site/downloads/ (two single sheets and one pack).
// Run: node scripts/worksheets/warning-signs.cjs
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
table.watch { font-size:8.2pt; } table.watch td, table.watch th { height:auto; text-align:center; padding:3.6px 5px; line-height:1.3; } table.watch tr.grp th { text-align:left; }
table.watch td:first-child { text-align:left; }
table.watch tr.grp th { background:#e3eeec; color:#2c6a66; }
.box { display:inline-block; width:11px; height:11px; border:1.3px solid #b9852c; border-radius:2px; }
.kid { font-size:11pt; }
.kid h1 { font-size:22pt; }
.detective { display:grid; grid-template-columns: 210px 1fr; gap:12px; align-items:start; }
table.scale td { height:44px; }
`;
const L = (n) => '<div class="line"></div>'.repeat(n);
const head = (title, sub) => `<header><div class="brand">ND Resources · free worksheet</div><h1>${title}</h1><p class="sub">${sub}</p></header>`;
const foot = `<p class="note">From the free guide “Warning signs before a meltdown in children” at neurodivergentresources.co.uk. You may print and copy this sheet for personal, family, school or clinical use. It is not a diagnostic or medical tool.</p>`;

const groups = [
  ["Body", ["Red, hot or pale face", "Tummy ache, sick, needs the toilet", "Clenched fists, tense, holding breath", "Chewing, biting nails, picking skin"]],
  ["Voice and words", ["Louder and faster, or very quiet", "Short answers or no answer", "Repeating questions or scripts", "“I don’t care”, “go away”, wants to leave"]],
  ["Movement", ["More stimming (or stimming stops)", "Pacing, bouncing, kicking, crashing", "Covering ears or eyes, hood up", "Hiding, or heading for the door"]],
  ["Behaviour and mood", ["Refusing, snapping, arguing", "Bossy or rigid about rules", "Silly, giggly, over-excited", "Clingy, or pushing people away", "Avoiding: excuses, distracting, negotiating"]],
  ["Quiet signs", ["Very still, quiet or “too good”", "Flat “I’m fine”, staring, spaced out"]],
];
const days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"];
const cells = days.map(() => '<td><span class="box"></span></td>').join("");
const rows = groups.map(([g, items]) => `<tr class="grp"><th colspan="8">${g}</th></tr>` + items.map((i) => `<tr><td>${i}</td>${cells}</tr>`).join("")).join("")
  + `<tr class="grp"><th colspan="8">Signs only my child has</th></tr>` + '<tr><td style="height:20px"></td>' + cells + "</tr>" + '<tr><td style="height:20px"></td>' + cells + "</tr>";

const sheets = {
  "warning-signs-watch-sheet": `<section class="sheet">${head("Warning signs watch sheet", "For parents and carers. Each evening, tick the signs you noticed that day. Use one sheet per week for two weeks, then look for the signs that came before hard moments.")}
<p style="margin-bottom:4px"><b>Child’s name:</b> ____________________ &nbsp; <b>Week starting:</b> ______________</p>
<table class="watch"><thead><tr><th style="width:44%">Sign</th>${days.map((d) => `<th style="text-align:center">${d}</th>`).join("")}</tr></thead><tbody>${rows}
<tr class="grp"><th colspan="8">What happened next?</th></tr><tr><td>Meltdown (M), shutdown (S), or calmed (C)</td>${days.map(() => "<td></td>").join("")}</tr></tbody></table>
<div class="grid2" style="margin-top:8px"><div class="field"><b>Signs that came before hard moments</b><span class="hint">these are your child’s key warning signs</span>${L(2)}</div><div class="field"><b>What helped when we spotted them early</b>${L(2)}</div></div>${foot}</section>`,

  "body-detective": `<section class="sheet kid">${head("Body detective", "Your body gives you clues before big feelings take over. Fill this in with a grown-up you trust, on a calm day.")}
<div class="detective">
<svg viewBox="0 0 200 330" width="200" height="330" role="img" aria-label="An outline of a body to draw on"><g fill="none" stroke="#1f2b33" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"><circle cx="100" cy="40" r="28"/><path d="M70 80Q100 70 130 80L138 182H62Z"/><path d="M70 84Q48 122 44 176M130 84Q152 122 156 176"/><circle cx="44" cy="183" r="7"/><circle cx="156" cy="183" r="7"/><path d="M68 182L72 300H94L98 198H102L106 300H128L132 182"/></g><text x="100" y="322" text-anchor="middle" font-size="10" fill="#55626a" font-family="DejaVu Sans, Verdana, sans-serif">Colour or draw where you feel it</text></svg>
<div>
<div class="zone green"><h2>My body clues</h2><p style="color:#55626a;font-size:9pt">hot face? tight tummy? fast heart? squeezy hands? need a wee?</p>${L(3)}</div>
<div class="zone amber"><h2>My thinking clues</h2><p style="color:#55626a;font-size:9pt">“Too much!” “I want to go home.” Noises feel too loud.</p>${L(3)}</div>
<div class="zone blue"><h2>My doing clues</h2><p style="color:#55626a;font-size:9pt">flap or fidget more? hide? get shouty? go quiet? want to run?</p>${L(3)}</div>
</div></div>
<h2>My 1 to 5 feelings scale</h2>
<table class="scale"><thead><tr><th style="width:9%">Number</th><th style="width:14%">My colour</th><th style="width:27%">How I feel</th><th style="width:25%">What my body does</th><th style="width:25%">What helps me</th></tr></thead><tbody>
${[5, 4, 3, 2, 1].map((n) => `<tr><td style="font-size:16pt;text-align:center;font-weight:bold;color:#2c6a66">${n}</td><td></td><td>${n === 5 ? '<span class="hint" style="color:#8a8f92">e.g. meltdown, can’t think</span>' : n === 1 ? '<span class="hint" style="color:#8a8f92">e.g. calm, happy</span>' : ""}</td><td></td><td></td></tr>`).join("")}
</tbody></table>
<div class="grid2" style="margin-top:8px"><div class="field"><b>My secret signal for “I’m getting full”</b>${L(1)}</div><div class="field"><b>Grown-ups who can help me</b>${L(1)}</div></div>${foot}</section>`,
};
const titles = { "warning-signs-watch-sheet": "Warning signs watch sheet", "body-detective": "Body detective" };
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
  await make("meltdown-warning-signs-pack.pdf", "Meltdown warning signs worksheets", Object.values(sheets).join(""));
  await b.close();
})();
