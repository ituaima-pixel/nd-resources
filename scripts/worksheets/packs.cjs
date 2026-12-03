// Builds ND Resources' own printable packs: the paid packs and the newsletter freebies listed in site/packs.json.
// The PDFs go to private/downloads/ (uploaded OUTSIDE public_html by the deploy, so they can only be
// downloaded through download.php with a link from us). Small preview pictures of three pages of
// each pack go to site/images/packs/ for the /printables/ page.
// Run: node scripts/worksheets/packs.cjs
const fs = require("fs");
const path = require("path");
let chromium;
try { ({ chromium } = require("playwright")); } catch (e) { ({ chromium } = require("playwright-core")); }

const ROOT = path.join(__dirname, "../..");
const OUT = path.join(ROOT, "private/downloads/");
const PREV = path.join(ROOT, "site/images/packs/");
fs.mkdirSync(OUT, { recursive: true });
fs.mkdirSync(PREV, { recursive: true });
const META = JSON.parse(fs.readFileSync(path.join(ROOT, "site/packs.json"), "utf8"));

const COL = { teal: ["#2c6a66", "#e7f1ef"], amber: ["#9a6413", "#fbf2e2"], blue: ["#38557a", "#eaf0f7"], plum: ["#6b3f6e", "#f4ecf4"], green: ["#3d6f47", "#ecf5ed"] };

const css = (c) => `
@page { size: A4; margin: 13mm 14mm 15mm; }
* { box-sizing: border-box; }
body { font-family: Verdana, "DejaVu Sans", sans-serif; color:#1f2b33; font-size:9.8pt; line-height:1.45; margin:0; --c:${c[0]}; --t:${c[1]}; }
.sheet { break-after: page; position: relative; min-height: 266mm; padding-bottom: 12mm; display:flex; flex-direction:column; }
.content { flex:1; display:flex; flex-direction:column; }
.content > table, .content > .grid2, .content > .grid3, .content > .field { flex-grow:1; }
.content > .grid2 > .field, .content > .grid3 > .field { display:flex; flex-direction:column; }
.sheet:last-child { break-after: auto; }
header { border-bottom:3px solid var(--c); padding-bottom:6px; margin-bottom:11px; }
.brand { color:var(--c); font-weight:bold; font-size:8.6pt; letter-spacing:.06em; text-transform:uppercase; display:flex; justify-content:space-between; }
.brand span:last-child { color:#6b767d; letter-spacing:0; text-transform:none; font-weight:normal; }
h1 { font-size:17pt; margin:3px 0; font-weight:600; line-height:1.2; }
.sub { color:#55626a; margin:0; }
h2 { font-size:11.5pt; color:var(--c); margin:11px 0 5px; }
h3 { font-size:10pt; margin:8px 0 3px; }
p { margin:0 0 6px; }
ul, ol { margin:0 0 6px; padding-left:17px; } li { margin:0 0 2px; }
.field { border:1px solid #d6d3c7; border-radius:6px; padding:5px 9px 3px; margin-bottom:7px; break-inside: avoid; display:flex; flex-direction:column; }
.lines { flex:1; background: repeating-linear-gradient(to bottom, transparent 0 20px, #d6d3c7 20px 21px); background-position: 0 0; }
.field b { display:block; font-size:9.4pt; }
.field .hint { color:#6b767d; font-size:8.3pt; display:block; }
.line { border-bottom:1px solid #d6d3c7; height:21px; }
.grid2 { display:grid; grid-template-columns:1fr 1fr; gap:7px 10px; }
.grid3 { display:grid; grid-template-columns:1fr 1fr 1fr; gap:7px 10px; }
table { width:100%; border-collapse:collapse; font-size:8.5pt; }
th, td { border:1px solid #cfccbf; padding:4px 5px; vertical-align:top; text-align:left; }
th { background:var(--t); font-weight:bold; }
td.h { height:var(--h, 34px); }
.box { border-radius:8px; padding:7px 11px; margin-bottom:8px; background:var(--t); break-inside: avoid; }
.box h2 { margin-top:0; }
.tick { list-style:none; padding-left:0; }
.tick.c2 { columns: 2; column-gap: 14px; }
.tick li { position:relative; padding-left:19px; margin-bottom:4px; break-inside: avoid; }
.tick li::before { content:""; position:absolute; left:0; top:2px; width:10px; height:10px; border:1.4px solid var(--c); border-radius:2px; background:#fff; }
.small { font-size:8.4pt; color:#55626a; }
.foot span:last-child { white-space:nowrap; }
.foot { position:absolute; bottom:0; left:0; right:0; font-size:7.6pt; color:#6b767d; border-top:1px solid #e3e0d6; padding-top:4px; display:flex; justify-content:space-between; gap:10px; }
.cover { display:flex; flex-direction:column; }
.cover .band { background:var(--c); color:#fff; border-radius:14px; padding:22px 24px 20px; margin-bottom:14px; }
.cover .band .brand { color:#fff; opacity:.9; } .cover .band .brand span:last-child { color:#fff; }
.cover .band h1 { font-size:24pt; margin:10px 0 6px; }
.cover .band p { margin:0; font-size:11pt; opacity:.95; }
.toc { counter-reset: s; list-style:none; padding:0; }
.toc li { counter-increment: s; padding:4px 0 4px 28px; position:relative; border-bottom:1px dashed #d6d3c7; }
.toc li::before { content: counter(s); position:absolute; left:0; top:3px; width:20px; height:20px; border-radius:50%; background:var(--t); color:var(--c); font-weight:bold; text-align:center; font-size:8.5pt; line-height:20px; }
.letter { border:1px solid #d6d3c7; border-radius:6px; padding:10px 14px; font-size:9.4pt; line-height:1.6; }
.blank { display:inline-block; border-bottom:1px solid #9aa3a8; min-width:120px; height:14px; vertical-align:bottom; }
.blank.w { min-width:240px; }
.cards { display:grid; grid-template-columns:1fr 1fr; gap:0; border:1.5px dashed #9aa3a8; }
.cards div { border:1.5px dashed #9aa3a8; height:52mm; display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; padding:10px; }
.cards strong { font-size:19pt; line-height:1.2; color:var(--c); }
.cards span { font-size:9pt; color:#55626a; margin-top:6px; }
.swap td:first-child { color:#8f3a27; } .swap td:last-child { color:#2f5b36; }
`;

const L = (n) => '<div class="line"></div>'.repeat(n);
const F = (title, hint, n) => `<div class="field"><b>${title}</b>${hint ? `<span class="hint">${hint}</span>` : ""}<div class="lines" style="min-height:${n * 21}px"></div></div>`;
const T = (heads, rows, h, widths) => `<table style="--h:${h || 34}px"><thead><tr>${heads.map((x, i) => `<th${widths && widths[i] ? ` style="width:${widths[i]}"` : ""}>${x}</th>`).join("")}</tr></thead><tbody>${
  (typeof rows === "number" ? Array.from({ length: rows }, () => heads.map(() => "")) : rows).map((r) => "<tr>" + r.map((c, i) => `<td class="${c ? "" : "h"}">${c || ""}</td>`).join("") + "</tr>").join("")}</tbody></table>`;
const tick = (items, cols) => `<ul class="tick${cols > 1 ? " c2" : ""}">${items.map((i) => `<li>${i}</li>`).join("")}</ul>`;

function packHtml(meta, label, sheets, footNote) {
  const c = COL[meta.colour] || COL.teal;
  const foot = (n) => `<div class="foot"><span>${footNote}</span><span>${n} of ${sheets.length}</span></div>`;
  const body = sheets.map((s, i) => {
    if (s.cover) return `<section class="sheet cover">${s.html}${foot(i + 1)}</section>`;
    return `<section class="sheet"><header><div class="brand"><span>ND Resources · ${label}</span><span>${meta.title}</span></div><h1>${s.title}</h1>${s.sub ? `<p class="sub">${s.sub}</p>` : ""}</header><div class="content">${s.html}</div>${foot(i + 1)}</section>`;
  }).join("");
  return `<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><title>${meta.title}</title><style>${css(c)}</style></head><body>${body}</body></html>`;
}
function cover(meta, label, intro, how, extra) {
  return { cover: true, html: `<div class="band"><div class="brand"><span>ND Resources · ${label}</span><span>neurodivergentresources.co.uk</span></div><h1>${meta.title}</h1><p>${intro}</p></div>
<div class="grid2" style="gap:14px"><div><h2>What is inside</h2><ol class="toc">${(meta.contents || []).slice(1).map((x) => `<li>${x}</li>`).join("")}</ol></div>
<div><h2>How to use it</h2>${how}${extra || ""}</div></div>` };
}

const PAID_FOOT = "© One Medic Ltd (ND Resources). For the buyer’s own personal, family, classroom or clinic use. Please do not share or resell this file. Not a diagnostic or medical tool.";
const FREE_FOOT = "© One Medic Ltd (ND Resources). Free for newsletter readers to print and copy for personal, family, school or clinic use. Not a diagnostic or medical tool.";
const M = Object.fromEntries(META.packs.concat(META.freebies).map((p) => [p.id, p]));

// ---------------------------------------------------------------- 1. Getting ready for an assessment
const assessment = [
  cover(M["assessment-ready"], "printable pack", "Gather what an assessment team will ask about, in one place, while you wait. For a child, a teenager or yourself, on the NHS or privately.",
    `<p>You do not need to fill in every page. Start with the ones that feel easiest. Little and often works better than one long sitting.</p>
<ul><li><b>For a child:</b> fill it in together where you can. Their own words are valuable, even a few.</li><li><b>For yourself:</b> ask a parent, sibling, partner or old friend to help with the early years pages if you can.</li><li><b>Keep copies.</b> Take photos of the pages and keep them with your letters and reports.</li><li><b>Send it ahead.</b> Many teams welcome information before the appointment. Ask how they would like it.</li></ul>
<div class="box"><h2>What assessors look for</h2><p>Autism and ADHD assessments look at how someone has been <b>since childhood</b>, across <b>different places</b> (home, school or work, with friends), and how much it <b>affects everyday life</b>. Strengths matter too. This pack is organised around those questions.</p></div>
<p class="small">This pack helps you prepare. It cannot tell you whether someone is autistic or has ADHD; only a qualified assessment can do that.</p>`),
  { title: "All about me", sub: "A one-page profile. Short notes and bullet points are perfect. Add a photo or drawing if you like.", html: `<div class="grid2">
${F("Name, and what I like to be called", "", 1)}${F("Age, school year or job", "", 1)}
${F("Things I am good at and proud of", "", 4)}${F("Things I love and could talk about for hours", "special interests, hobbies, games, animals, topics", 4)}
${F("Things I find hard", "e.g. making friends, noise, starting tasks, sitting still, changes", 4)}${F("Things that help me", "e.g. warnings before changes, quiet space, movement breaks, written instructions", 4)}
${F("How I communicate best", "talking, writing, typing, pictures; time to answer; one question at a time", 3)}${F("Sensory things", "sounds, lights, smells, textures, foods, clothes I seek out or avoid", 3)}
${F("What I want people to know about me", "", 4)}${F("What I hope the assessment will help with", "", 4)}</div>` },
  { title: "Early years and growing up", sub: "Assessors usually ask about early childhood. Use red books, baby books, photos, videos, school reports and family memories. Write ‘don’t know’ where you are unsure: that is fine.", html: `
${T(["Area", "What do you or family remember? Roughly how old?"], [["<b>First words and talking</b><br><span class='small'>early, late, unusual words or phrases, repeating</span>", ""], ["<b>Walking, coordination</b><br><span class='small'>crawling, falls, riding a bike, handwriting</span>", ""], ["<b>Play</b><br><span class='small'>lining up, pretend play, playing alone or with others</span>", ""], ["<b>Friendships</b><br><span class='small'>nursery and primary school, one close friend, older or younger friends</span>", ""], ["<b>Routines and change</b><br><span class='small'>upset by changes, same foods, same routes</span>", ""], ["<b>Sensory</b><br><span class='small'>noise, labels, hair cuts, teeth brushing, foods</span>", ""], ["<b>Activity and attention</b><br><span class='small'>always on the go, dreamy, losing things, risk-taking</span>", ""], ["<b>Sleep, eating, toileting</b>", ""], ["<b>Emotions</b><br><span class='small'>big reactions, meltdowns, shutdowns, worries</span>", ""], ["<b>What teachers said</b><br><span class='small'>reports, parents’ evenings</span>", ""]], 0, ["32%", "68%"]).replace(/<td class="h"><\/td>/g, '<td style="height:44px"></td>')}` },
  { title: "What we notice now", sub: "Write examples, not just labels. ‘Covers ears in the dinner hall and eats in the library’ tells an assessor more than ‘sensory issues’.", html: `
${T(["", "At home", "At school, college or work", "With friends and out and about"], [["<b>Talking and understanding others</b>", "", "", ""], ["<b>Friendships and social energy</b>", "", "", ""], ["<b>Focus, starting and finishing tasks</b>", "", "", ""], ["<b>Restlessness and impulsivity</b>", "", "", ""], ["<b>Routines, changes, transitions</b>", "", "", ""], ["<b>Sensory</b>", "", "", ""], ["<b>Emotions, worry, meltdowns or shutdowns</b>", "", "", ""], ["<b>Strengths seen here</b>", "", "", ""]], 0, ["19%", "27%", "27%", "27%"]).replace(/<td class="h"><\/td>/g, '<td style="height:60px"></td>')}
<p class="small" style="margin-top:6px">Tip: if things look very different at school or work than at home (for example calm all day, then exhausted or upset at home), write that down. It is common, especially when someone is masking.</p>` },
  { title: "Two-week observation diary", sub: "Jot one or two lines a day. Patterns over two weeks are more useful than one bad day.", html: `
${T(["Day", "What happened (good and hard)", "Where, and what was going on before?", "What helped?"], 14, 30, ["11%", "37%", "30%", "22%"])}
<h2>Patterns I noticed</h2>${L(3)}` },
  { title: "Evidence checklist", sub: "Tick what you have, and note where it is. You don’t need everything: bring what you can.", html: `<div class="grid2"><div>
<h2>Health and development</h2>${tick(["Red book (personal child health record)", "Letters from health visitor, GP, paediatrician", "Speech and language therapy reports", "Occupational therapy or physiotherapy reports", "Hearing and eyesight test results", "CAMHS or mental health letters", "List of current medicines"])}
<h2>School, college or work</h2>${tick(["School reports, especially primary school", "SEN support plan, IEP or pupil passport", "EHC plan or draft, if any", "Educational psychologist report", "Attendance record", "Letters about behaviour, exclusions or reduced timetables", "Work appraisals or feedback (adults)"])}
</div><div>
<h2>Your own records</h2>${tick(["This pack’s profile, history and diary pages", "Short videos at home (ask first; keep them kind)", "Screening questionnaires already filled in", "Notes from family members", "Examples of writing, drawings, messages"])}
<h2>Referral details</h2>${tick(["Referral letter and date", "Waiting list confirmation", "Right to choose provider details (England)", "Reference or NHS number", "Name of anyone who can be contacted"])}
${F("Where I keep all this", "folder, email label, phone album", 2)}</div></div>` },
  { title: "Asking school or college for information", sub: "Copy, adapt and send to the SENCo or head of year. Schools are often asked to fill in a form by the assessment team too, so mention it.", html: `<div class="letter">
<p>Dear <span class="blank"></span>,</p>
<p>My child, <span class="blank"></span> (date of birth <span class="blank"></span>, class or tutor group <span class="blank"></span>), is waiting for an assessment for <span class="blank"></span> with <span class="blank w"></span>.</p>
<p>To help the assessment team get a full picture, I would be grateful if you could share your observations of how <span class="blank"></span> manages in school. It would help to know about:</p>
<ul><li>how they get on with other pupils, at lessons and at break and lunch</li><li>how they cope with changes, noise, busy places and transitions</li><li>their attention, organisation and how they start and finish work</li><li>their emotions and how they show they are worried or overwhelmed</li><li>any support, adjustments or plans already in place, and what helps</li><li>their strengths and what they enjoy</li><li>attendance, and any incidents or concerns</li></ul>
<p>If the assessment team sends you a questionnaire, please could you complete it and let me know when it has been returned. I would also welcome a copy of any SEN support plan or pupil profile, and a short meeting if that is easier.</p>
<p>Thank you for your help.</p><p>Kind regards,</p><p><span class="blank w"></span><br>Phone or email: <span class="blank w"></span></p></div>
<p class="small" style="margin-top:8px">For an adult: you can ask a former school for old reports, or a college or university disability service for its notes. Schools must give you a copy of your child’s educational record in England on written request (from maintained schools) within 15 school days.</p>` },
  { title: "On the day", sub: "Fill this in the week before. Bring it with you.", html: `<div class="grid2"><div>
<h2>What to bring</h2>${tick(["This pack and your evidence folder", "Glasses, hearing aids, comfort items", "Snacks and a drink", "Something calming to do while waiting", "Questions (below)", "A notebook, or ask if you can record the feedback"])}
<h2>Adjustments to ask for</h2><p class="small">Ask the team before the day. Reasonable adjustments are a legal right under the Equality Act 2010.</p>${tick(["A quiet or dimmed waiting area", "Breaks, or splitting into two appointments", "Questions in writing beforehand", "Extra time to answer", "A support person with me", "Video or face-to-face, whichever is easier", "Clear information about who I will meet"])}
</div><div>${F("Who is coming, and how we are getting there", "", 2)}
${F("The three things I most want the assessor to know", "", 5)}
<h2>Questions you might ask</h2>${tick(["How long will it take, and will there be breaks?", "Who will I meet, and what will happen?", "When and how will we hear the outcome?", "Will we get a written report, and when?", "What happens if you need more information?", "What support is available after the assessment, whatever the result?"])}
${F("My own questions", "", 3)}</div></div>` },
  { title: "After the assessment", sub: "Feedback can be a lot to take in. Write things down, and come back to this page over the next few weeks.", html: `<div class="grid2">
${F("What was the outcome?", "including any ‘not at this time’ or further assessment", 3)}${F("Strengths the team described", "", 3)}
${F("Recommendations in the report", "", 5)}${F("Things I don’t understand yet or want to ask", "", 5)}</div>
<h2>Next steps</h2>${T(["What to do", "Who", "By when", "Done"], [["Read the full report and check facts are correct", "", "", ""], ["Share the report with school, college, work or GP (your choice)", "", "", ""], ["Ask for a review of support (SEN support, workplace adjustments)", "", "", ""], ["Look up post-diagnosis support, courses or groups", "", "", ""], ["Book a follow-up, medicine review or onward referral", "", "", ""], ["", "", "", ""], ["", "", "", ""]], 28, ["52%", "20%", "18%", "10%"])}
<p class="small" style="margin-top:6px">If there was no diagnosis, you can still ask for support based on needs. Ask what the team thinks explains the difficulties, and whether any other assessment is recommended.</p>` },
  { title: "Waiting list and contacts log", sub: "Keep a record of every call, email and letter. It makes chasing much easier.", html: `
${T(["Date", "Who I spoke to (service, name, number)", "What they said", "What happens next, and when to chase"], 13, 40, ["11%", "27%", "34%", "28%"])}
${F("Useful numbers and references", "referral reference, NHS number, provider phone and email", 2)}` },
];

// ---------------------------------------------------------------- 2. School and SEND
const school = [
  cover(M["school-send"], "printable pack", "Plan school meetings, keep track of what was agreed, and build the evidence for SEN support or an EHC needs assessment.",
    `<p>Use the pages you need. Many parents start with the <b>pupil profile</b> and the <b>meeting planner</b>.</p>
<ul><li>Fill in the profile with your child if you can. Their own words carry weight.</li><li>Take the meeting planner to every meeting, and write the actions down before you leave.</li><li>Keep the evidence log going all year. It is the backbone of any request for more support.</li></ul>
<div class="box"><h2>SEND support across the UK</h2><p><b>England:</b> SEN support, then an Education, Health and Care (EHC) needs assessment and plan. <b>Wales:</b> Additional Learning Needs (ALN) and an Individual Development Plan (IDP). <b>Scotland:</b> Additional Support for Learning, and in some cases a Co-ordinated Support Plan (CSP). <b>Northern Ireland:</b> SEN stages and a Statement. Most pages work everywhere; the letter outline on page 8 is for England.</p></div>
<p class="small">Free independent advice: your local SENDIASS (England), IPSEA, Contact, SNAP Cymru (Wales), Enquire (Scotland), SENAC (Northern Ireland).</p>`),
  { title: "One-page pupil profile", sub: "For teachers, supply staff and lunchtime staff. Keep it short and practical. Update it every term.", html: `<div class="grid2">
${F("Name, class and photo or drawing", "", 2)}${F("What people like and admire about me", "", 2)}
${F("What I enjoy and am good at", "", 4)}${F("What I find hard at school", "", 4)}
${F("Signs I am starting to struggle", "e.g. going quiet, fidgeting more, hiding under my hood, asking to go to the toilet a lot", 4)}${F("What helps when I am struggling", "e.g. a quiet word, a movement break, a pass to a calm space, less talking", 4)}
${F("How to help me learn", "e.g. written steps, chunking work, checking I have started, seating", 4)}${F("Please don’t…", "e.g. ask me to read aloud without warning, take away break as a punishment", 4)}
${F("My communication", "how I ask for help, how to give instructions", 3)}${F("Sensory needs", "noise, lights, smells, uniform, lunch hall", 3)}</div>` },
  { title: "School day map", sub: "Go through a normal week together. Colour or mark each part: easy, OK, hard. Patterns show what to change first.", html: `
${T(["Time", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], [["Getting ready and the journey", "", "", "", "", ""], ["Arriving and registration", "", "", "", "", ""], ["Lesson 1", "", "", "", "", ""], ["Lesson 2", "", "", "", "", ""], ["Break time", "", "", "", "", ""], ["Lesson 3", "", "", "", "", ""], ["Lunch", "", "", "", "", ""], ["Lesson 4", "", "", "", "", ""], ["Lesson 5", "", "", "", "", ""], ["Home time and after school", "", "", "", "", ""]], 0, ["20%", "16%", "16%", "16%", "16%", "16%"]).replace(/<td class="h"><\/td>/g, '<td style="height:40px"></td>')}
<div class="grid2" style="margin-top:8px">${F("Hardest parts of the week, and why", "", 3)}${F("Best parts of the week, and why", "", 3)}</div>` },
  { title: "Support and adjustments ideas", sub: "Tick ideas to discuss with school. Not all will fit every child. Schools must make reasonable adjustments for disabled pupils under the Equality Act 2010, with or without a diagnosis.", html: `<div class="grid2"><div>
<h2>Sensory</h2>${tick(["Ear defenders or ear plugs allowed", "Quiet place to eat lunch", "Seat away from doors, windows, busy areas", "Uniform adjustments (soft fabrics, no tie)", "Leave lessons a few minutes early to avoid crowds", "Movement or sensory breaks"])}
<h2>Communication and learning</h2>${tick(["Instructions written down or on the board", "One instruction at a time", "Check-in after starting a task", "Chunked work with clear end points", "Visual timetable or planner", "Extra processing time; no cold-calling", "Alternative ways to show learning", "Homework reduced or adapted"])}
</div><div>
<h2>Emotions and wellbeing</h2>${tick(["Named trusted adult and daily check-in", "Exit or time-out pass, no questions asked", "Calm space to go to", "Warning before changes, supply teachers, trips", "Low-demand start to the day", "Plan for after an incident (repair, not punishment)"])}
<h2>Social times</h2>${tick(["Lunchtime club or structured activity", "Buddy system", "Option to stay in on busy days"])}
<h2>Exams and organisation</h2>${tick(["Access arrangements (extra time, rest breaks, small room)", "Copy of the timetable at home", "Lockers or a set place for belongings", "Reminders for kit and deadlines"])}</div></div>` },
  { title: "School meeting planner", sub: "Use one for every meeting. Ask for the meeting purpose and who will attend beforehand.", html: `<div class="grid2">
${F("Date, time and who is coming", "", 2)}${F("What is this meeting for?", "review, concerns, plan, EHC, return to school", 2)}</div>
<h2>Before</h2><div class="grid2">${F("My top three concerns", "", 4)}${F("What is going well", "", 4)}
${F("Evidence I will bring", "diary, reports, examples, my child’s views", 3)}${F("What I would like to ask for", "", 3)}</div>
${F("My child’s own views", "in their words, a drawing or a message", 3)}
<h2>After</h2>${T(["What was agreed", "Who will do it", "By when"], 4, 30, ["58%", "24%", "18%"])}
<p class="small" style="margin-top:6px">Tip: email a short summary of the actions to everyone after the meeting (“Thank you for meeting today. My notes of what we agreed are…”). It becomes a written record.</p>` },
  { title: "Meeting notes and actions log", sub: "Keep every meeting on one page so you can see what has, and hasn’t, happened.", html: `
${T(["Date", "Meeting and who attended", "What was agreed", "Who and by when", "Done? Review date"], 9, 66, ["10%", "21%", "33%", "18%", "18%"])}` },
  { title: "Home and school communication sheet", sub: "A simple daily or weekly note between home and school. Agree with school how it will travel (bag, email, app).", html: `
${T(["Day", "From home: sleep, mood, anything that happened", "From school: how the day went, what helped", "Anything to try or watch for"], [["Mon", "", "", ""], ["Tue", "", "", ""], ["Wed", "", "", ""], ["Thu", "", "", ""], ["Fri", "", "", ""]], 0, ["8%", "31%", "31%", "30%"]).replace(/<td class="h"><\/td>/g, '<td style="height:92px"></td>')}
<div class="grid2" style="margin-top:8px">${F("This week’s win", "", 2)}${F("Something to work on next week", "", 2)}</div>` },
  { title: "Asking for an EHC needs assessment (England)", sub: "A parent, a young person aged 16 to 25, or the school can ask the local authority (LA). Send it to the LA’s SEN team by email and keep a copy. This is an outline: add your own details.", html: `<div class="letter">
<p>To: SEN team, <span class="blank w"></span> Council &nbsp;&nbsp; Date: <span class="blank"></span></p>
<p><b>Request for an Education, Health and Care needs assessment</b><br>Child or young person: <span class="blank"></span> Date of birth: <span class="blank"></span><br>School or setting: <span class="blank w"></span></p>
<p>I am writing to request an EHC needs assessment for my child under section 36 of the Children and Families Act 2014.</p>
<p>I believe my child has, or may have, special educational needs and that it may be necessary for special educational provision to be made through an EHC plan. In summary:</p>
<p><b>Their needs:</b> <span class="small">(communication, learning, social and emotional, sensory, physical; diagnosis or assessment if any)</span></p>${L(3)}
<p><b>The support already in place and how they are progressing:</b> <span class="small">(what school has tried, for how long, and what has changed)</span></p>${L(3)}
<p><b>Why more is needed:</b> <span class="small">(attendance, progress, wellbeing, exclusions, what professionals have advised)</span></p>${L(3)}
<p>I enclose: <span class="blank w"></span></p>
<p>Please confirm you have received this request and let me know your decision within six weeks, as required by the SEND Regulations 2014.</p><p>Yours faithfully, <span class="blank w"></span></p></div>
<p class="small" style="margin-top:6px">The LA must decide within 6 weeks whether to assess. If it says no, you can appeal to the SEND Tribunal (after considering mediation). The whole process to a final plan should take no more than 20 weeks. Check the latest rules: changes to SEND were being consulted on when this pack was written.</p>` },
  { title: "Evidence log", sub: "Every report, email and observation that shows your child’s needs and what has (or hasn’t) helped.", html: `
${T(["Date", "Source (who wrote or said it)", "What it shows", "Where it is kept"], 15, 38, ["12%", "25%", "43%", "20%"])}` },
  { title: "Moving up: new class or new school", sub: "Start planning one or two terms ahead. Small steps and plenty of warning help most children.", html: `<div class="grid2">
${F("What is changing?", "new teacher, classroom, building, school, timetable", 2)}${F("Key dates", "visits, taster days, start date", 2)}
${F("Worries (in my child’s words)", "", 4)}${F("Things they are looking forward to", "", 4)}</div>
<h2>Transition checklist</h2>${tick(["Extra visits, at quiet times first", "Photos of the building, rooms, toilets, staff", "Meet the new key adult before the first day", "Pupil profile shared with new teachers", "Copy of the new timetable and a map", "Plan for lunch, break and where to go if overwhelmed", "Same support continues from day one (written down)", "Plan for the first week: shorter days if needed", "Review meeting booked for half term"], 2)}
${F("Who is responsible at the new school or class?", "name, role, how to contact them", 2)}` },
];

// ---------------------------------------------------------------- 3. Adult everyday life planner
const adult = [
  cover(M["adult-everyday"], "printable pack", "Plan around your energy, notice burnout early, and get ready to ask for what you need at work and at the GP.",
    `<p>This planner is for autistic, ADHD and AuDHD adults, with or without a formal diagnosis. Use any page, in any order, as often as you like. Print extra copies of the weekly pages.</p>
<ul><li><b>Start small.</b> The energy page and the burnout plan are good first pages.</li><li><b>Be honest, not perfect.</b> Nobody else needs to see this unless you choose.</li><li><b>Share if it helps.</b> The workplace and appointment pages are written so you can hand them over or read from them.</li></ul>
<div class="box"><h2>Why energy?</h2><p>Many neurodivergent adults spend extra energy on things others find automatic: noise, small talk, switching tasks, masking. Planning around energy, not just time, can make weeks more manageable and help prevent burnout.</p></div>
<p class="small">If you are struggling to cope, or feel unsafe, talk to your GP or call Samaritans free on 116 123. In an emergency call 999.</p>`),
  { title: "My energy", sub: "List what drains you and what refills you. Rate each one from 1 (a little) to 5 (a lot).", html: `<div class="grid2"><div>
<h2>What drains me</h2>${T(["Drain", "1 to 5"], 12, 26, ["82%", "18%"])}
<p class="small" style="margin-top:4px">Ideas: phone calls, open-plan offices, commuting, socialising, unexpected changes, admin, decisions, masking, bright shops, hunger.</p></div><div>
<h2>What refills me</h2>${T(["Refill", "1 to 5"], 12, 26, ["82%", "18%"])}
<p class="small" style="margin-top:4px">Ideas: time alone, special interests, movement, nature, music, pets, a favourite show, stimming, sleep, being with people who don’t need you to mask.</p></div></div>
<div class="grid2" style="margin-top:6px">${F("My warning sign that my energy is low", "", 2)}${F("My non-negotiable refill each day", "", 2)}</div>` },
  { title: "My week, planned around energy", sub: "Add fixed things first. Mark big drains with a ▲ and plan a refill (★) after each one. Leave empty space on purpose.", html: `
${T(["", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"], [["Morning", "", "", "", "", "", "", ""], ["Afternoon", "", "", "", "", "", "", ""], ["Evening", "", "", "", "", "", "", ""], ["Energy at end of day (1 to 5)", "", "", "", "", "", "", ""]], 0, ["16%", "12%", "12%", "12%", "12%", "12%", "12%", "12%"]).replace(/<td class="h"><\/td>/g, '<td style="height:105px"></td>')}
<div class="grid3" style="margin-top:8px">${F("Top three this week", "", 3)}${F("Can wait or be dropped", "", 3)}${F("Ask for help with", "", 3)}</div>` },
  { title: "My sensory profile", sub: "For each sense, note what you seek out, what you avoid, and what helps. Interoception is how you notice signals inside your body.", html: `
${T(["Sense", "I seek out", "I avoid or find hard", "What helps"], [["<b>Sound</b>", "", "", ""], ["<b>Sight and light</b>", "", "", ""], ["<b>Touch and clothes</b>", "", "", ""], ["<b>Smell</b>", "", "", ""], ["<b>Taste and food textures</b>", "", "", ""], ["<b>Movement and balance</b>", "", "", ""], ["<b>Body position and pressure</b>", "", "", ""], ["<b>Interoception</b><br><span class='small'>hunger, thirst, needing the toilet, pain, temperature, emotions</span>", "", "", ""]], 0, ["19%", "27%", "27%", "27%"]).replace(/<td class="h"><\/td>/g, '<td style="height:62px"></td>')}` },
  { title: "Masking and recovery log", sub: "Masking means hiding or changing how you naturally are to fit in. Notice where you do it and what it costs, without judging yourself.", html: `
${T(["Date", "Where, and who with", "How much I masked (1 to 5)", "How I felt after", "What helped me recover"], 10, 44, ["11%", "25%", "14%", "25%", "25%"])}
<div class="grid2" style="margin-top:8px">${F("Places or people where I can unmask", "", 3)}${F("One place I could mask a little less", "", 3)}</div>` },
  { title: "Burnout early warning and recovery plan", sub: "Write this when you feel OK. Share it with someone you trust so they can help you notice the signs.", html: `<div class="grid2">
${F("My early signs", "e.g. more shutdowns, losing words, can’t do things I usually can, more sensitive to noise, sleeping badly", 5)}${F("What usually comes before burnout", "e.g. a busy period at work, a move, illness, lots of socialising", 5)}</div>
<h2>When I notice the signs, I will…</h2>${tick(["Cancel or postpone something non-essential", "Tell someone (name):", "Ask for adjustments or time off at work", "Lower expectations: simple food, minimum chores", "Protect sleep and rest time", "Spend time on special interests without guilt", "Reduce sensory load (headphones, sunglasses, dim lights)", "Book a GP appointment if it lasts more than two weeks"], 2)}
<div class="grid2">${F("People who help, and how", "", 3)}${F("Things that make it worse", "", 3)}
${F("Signs I am recovering", "", 3)}${F("How I will return slowly", "", 3)}</div>` },
  { title: "Workplace adjustments planner", sub: "Use this to prepare for a conversation with your manager, HR or occupational health, or an Access to Work application. You do not need a diagnosis to ask.", html: `
${T(["What I find hard at work", "How it affects my work", "Adjustment that would help"], 5, 46, ["34%", "33%", "33%"])}
<h2>Adjustment ideas</h2>${tick(["Quiet desk, or working from home some days", "Noise-cancelling headphones", "Written instructions and meeting agendas", "Fewer, planned meetings; cameras optional", "Flexible start and finish times", "Regular one-to-ones with clear priorities", "Movement breaks", "Task management tools or software", "Job coach or workplace assessment (Access to Work)", "Time to process before answering"], 2)}
${F("Who I will talk to, and when", "", 2)}
<p class="small">Access to Work (gov.uk/access-to-work) can pay for support such as coaching, equipment or a workplace assessment. Employers must make reasonable adjustments for disabled employees under the Equality Act 2010.</p>` },
  { title: "Health appointment planner", sub: "Appointments are short. Write the important things down and read from this page, or hand it over.", html: `<div class="grid2">
${F("Appointment with, date and time", "", 1)}${F("Adjustments I need", "e.g. first or last appointment, quiet waiting area, written summary, extra time", 1)}</div>
${F("The main reason I am here (one or two sentences)", "", 3)}
${T(["What I have noticed", "When it started", "How it affects my life"], 4, 40, ["44%", "18%", "38%"])}
<div class="grid2" style="margin-top:8px">${F("Things I have tried", "", 3)}${F("Medicines and supplements I take", "", 3)}
${F("Questions I want to ask", "", 4)}${F("What the doctor said and what happens next", "", 4)}</div>
<p class="small">Tip: you can say “I am autistic” or “I have ADHD” and ask for information in writing. You can ask for a longer appointment and for adjustments to be added to your GP record (the Reasonable Adjustment Flag in England).</p>` },
  { title: "Life admin tracker", sub: "Bills, renewals and appointments in one place. Set a regular ‘admin hour’ and use this page then.", html: `
${T(["Thing to sort", "Due date", "Reminder set?", "Done", "Notes (reference numbers, phone numbers)"], 14, 32, ["32%", "13%", "13%", "9%", "33%"])}
${F("Regular things to check each month", "e.g. direct debits, prescriptions, car tax, MOT, TV licence, passport, council tax, pet insurance", 2)}` },
  { title: "Start and end of day checklists", sub: "Make the checklists your own. Laminate them, or put them in a plastic sleeve and tick with a whiteboard pen.", html: `<div class="grid2"><div class="box"><h2>Start of day</h2>${tick(["Medicine", "Water and breakfast", "Check today’s plan (only today)", "Pick the one thing that matters most", "Check: keys, phone, wallet, headphones, charger", "Plan one refill for today", "", "", "", ""])}</div>
<div class="box"><h2>End of day</h2>${tick(["Write tomorrow’s first task", "Put keys, bag and charger in the same place", "Clothes ready for tomorrow", "Quick tidy: 5 minutes only", "Screens down 30 minutes before bed", "Something kind for myself", "", "", "", ""])}</div></div>
${F("Things I always forget (add them above)", "", 3)}
${F("My ‘good enough’ day looks like…", "", 3)}` },
];

// ---------------------------------------------------------------- 4. Clinician toolkit
const clinician = [
  cover(M["clinician-toolkit"], "clinician toolkit", "Original checklists and templates for the work around an autism or ADHD assessment: preparing, adjustments, differentials, report quality, feedback and signposting.",
    `<p>These pages support your existing process. They do not replace standardised instruments, training, supervision, NICE guidance (NG87, CG128, CG142) or your organisation’s policies.</p>
<ul><li>Adapt them to your service and add your logo or details where useful.</li><li>The adjustments form (page 3) and signposting sheet (page 9) are designed to give to the person you are assessing or their family.</li><li>Use the report checklist and CPD log for peer review and appraisal.</li></ul>
<div class="box"><h2>Principles</h2><p>Strengths alongside needs. Lived experience as evidence. Adjust the process, not the person. Clear, honest outcomes in plain language, with next steps whatever the result.</p></div>
<p class="small">Licensed for use by the buyer in their own clinical practice or team. Please ask before sharing across a whole organisation.</p>`),
  { title: "Pre-assessment information checklist", sub: "Before the appointment. Tick when received or reviewed, and note gaps.", html: `<div class="grid2"><div>
<h2>Referral and consent</h2>${tick(["Referral reason and question clear", "Consent to assess, and to contact school or others", "Who has parental responsibility (children)", "Capacity considered (adults)", "Preferred name, pronouns, communication needs", "Interpreter or advocate needed"])}
<h2>Background information</h2>${tick(["Developmental history from a parent or someone who knew them", "School or college information (or employer, if relevant)", "Previous assessments and reports", "Screening questionnaires returned and scored", "Current support plans (SEN support, EHC plan)"])}</div><div>
<h2>Health</h2>${tick(["Hearing and vision checked recently", "Physical health, medicines, sleep", "Mental health history and current risk", "Substance use (adults and older teens)", "Family history of neurodevelopmental conditions"])}
<h2>Safety and context</h2>${tick(["Safeguarding concerns and involved services", "Trauma, care experience, adverse experiences", "Recent life events or changes", "Language and cultural context"])}
${F("Information still missing, and who will get it", "", 4)}</div></div>` },
  { title: "Appointment adjustments form", sub: "For the person being assessed (or their parent or carer) to fill in before the appointment. Please return it to us by: ____________", html: `
<p>We want the assessment to be as comfortable as possible. Tell us what would help. There are no wrong answers.</p><div class="grid2"><div>
<h2>The room and waiting area</h2>${tick(["Dim or natural light", "Quiet waiting area, or wait in the car until called", "Fewer people in the room", "Somewhere to move or pace", "Bring my own comfort items or fidgets"])}
<h2>Talking and communication</h2>${tick(["Questions in writing before the day", "Time to think before answering", "Typing or writing my answers", "Plain, direct language", "Fewer eye contact expectations", "A support person to help me explain"])}</div><div>
<h2>Timing</h2>${tick(["Morning", "Afternoon", "Breaks every ____ minutes", "Split into two shorter appointments", "Video call for some parts"])}
<h2>Knowing what to expect</h2>${tick(["Photos of the building and room", "Names and photos of the team", "A plan of what will happen, in order", "Being told how long each part takes"])}
${F("Anything else we should know?", "sensory needs, triggers, what helps if you feel overwhelmed", 4)}</div></div>
${F("Name and date", "", 1)}` },
  { title: "Assessment day plan", sub: "One per appointment. Plan the order, timings and breaks in advance and share a simple version with the person.", html: `<div class="grid2">
${F("Name, date, location or video link", "", 2)}${F("Clinicians and roles", "", 2)}</div>
${T(["Time", "Part of the assessment", "Who", "Adjustments or notes"], [["", "Welcome, consent, explain the plan", "", ""], ["", "", "", ""], ["", "Break", "", ""], ["", "", "", ""], ["", "", "", ""], ["", "Break", "", ""], ["", "", "", ""], ["", "Close: what happens next, when they will hear", "", ""]], 0, ["11%", "39%", "17%", "33%"]).replace(/<td class="h"><\/td>/g, '<td style="height:40px"></td>')}
<div class="grid2" style="margin-top:8px">${F("Adjustments agreed (from the form)", "", 3)}${F("After the session: observations to follow up", "", 3)}</div>` },
  { title: "Differential and co-occurring conditions prompts", sub: "Prompts to consider and document. Many of these co-occur rather than exclude: note what you considered and why.", html: `
${T(["Consider", "Questions to ask yourself", "Considered? Notes"], [["<b>Hearing, vision, physical health</b>", "Have sensory or medical causes been checked? Sleep problems, thyroid, epilepsy, medicines?", ""], ["<b>Language disorder</b>", "Are difficulties mainly with structural language rather than social communication?", ""], ["<b>Learning disability</b>", "Are difficulties in line with general developmental level?", ""], ["<b>Anxiety</b>", "Is anxiety driving avoidance, or is it secondary to unmet needs? Both?", ""], ["<b>Depression and low mood</b>", "Are attention or social changes recent, with low mood? Lifelong pattern?", ""], ["<b>Trauma, attachment, care experience</b>", "Developmental trauma can look similar. What does the history from early childhood show?", ""], ["<b>OCD and tics</b>", "Repetitive behaviours driven by anxiety and intrusive thoughts, or by enjoyment and regulation?", ""], ["<b>ADHD and autism together</b>", "If assessing for one, have you screened for the other?", ""], ["<b>Specific learning differences</b>", "Dyslexia, dyspraxia (DCD), dyscalculia?", ""], ["<b>Substance use, bipolar, psychosis, personality</b>", "Adults and older teens: timeline, episodic or lifelong?", ""]], 0, ["24%", "46%", "30%"]).replace(/<td class="h"><\/td>/g, '<td style="height:44px"></td>')}` },
  { title: "Report quality checklist", sub: "Before you sign off a report. Good for peer review too.", html: `<div class="grid2"><div>
<h2>Structure and evidence</h2>${tick(["Reason for referral and question answered clearly", "Sources of information listed, with dates", "Developmental history summarised", "Observations across settings described", "Each relevant diagnostic criterion linked to specific evidence", "Differentials and co-occurring conditions discussed", "Tools named correctly, with versions; no copyrighted items reproduced", "Outcome stated clearly, including ‘not met’ with reasons"])}</div><div>
<h2>Language and usefulness</h2>${tick(["Strengths described as fully as needs", "Neurodiversity-affirming, non-judgemental language", "Person’s own views and words included", "Plain-language summary at the start", "Recommendations specific, practical and owned", "Separate recommendations for home, school or work, health", "Signposting included whatever the outcome", "Jargon explained; abbreviations written out", "Factual check offered before the final version"])}</div></div>
${F("Peer reviewer comments", "", 4)}` },
  { title: "Affirming language quick reference", sub: "Many autistic adults prefer identity-first language (‘autistic person’); some prefer person-first. Ask, and follow the person’s preference.", html: `
<table class="swap"><thead><tr><th style="width:50%">Instead of</th><th>Try</th></tr></thead><tbody>
<tr><td>suffers from autism / ADHD</td><td>is autistic / has ADHD</td></tr>
<tr><td>high-functioning, low-functioning</td><td>describe specific needs and strengths, e.g. “needs support with…”</td></tr>
<tr><td>symptoms (of autism)</td><td>traits, characteristics, differences</td></tr>
<tr><td>obsessions</td><td>special interests, passions, deep interests</td></tr>
<tr><td>challenging behaviour, tantrums</td><td>distressed behaviour, meltdown, shutdown, signs of overwhelm</td></tr>
<tr><td>lacks empathy, lacks social skills</td><td>communicates differently; describe the specific difference</td></tr>
<tr><td>non-compliant, refuses</td><td>finds this demand difficult; anxiety-related avoidance</td></tr>
<tr><td>attention-seeking</td><td>connection-seeking; trying to communicate a need</td></tr>
<tr><td>risk of autism, at risk</td><td>chance of being autistic, likelihood</td></tr>
<tr><td>normal, typical child</td><td>non-autistic, neurotypical</td></tr>
<tr><td>poor eye contact (as a deficit)</td><td>uses less eye contact; may listen better without it</td></tr>
<tr><td>stims inappropriately</td><td>stims (a regulating behaviour); describe only if it affects safety</td></tr>
<tr><td>mild autism, a bit ADHD</td><td>describe the profile and support needs</td></tr>
</tbody></table>
<p class="small" style="margin-top:8px">See our free guide: neurodivergentresources.co.uk/professionals/neurodiversity-affirming-language/</p>
${F("Phrases our team wants to change", "", 3)}` },
  { title: "Feedback appointment plan", sub: "Sharing an outcome well matters as much as the assessment. Plan it, and allow time for questions and feelings.", html: `
${T(["Step", "What to cover", "Notes"], [["<b>1. Settle and check in</b>", "How are they feeling? Who is here? Any adjustments? Agree how you will share the outcome.", ""], ["<b>2. Recap</b>", "Why they came, what was done, which information was used.", ""], ["<b>3. Outcome</b>", "Say it clearly and early. Then pause.", ""], ["<b>4. Explain</b>", "What it means for this person, using their examples. Strengths first or alongside.", ""], ["<b>5. Feelings and questions</b>", "Relief, grief, doubt and joy are all common. Invite questions; nothing is silly.", ""], ["<b>6. Next steps</b>", "Report timing, recommendations, support, follow-up, onward referrals.", ""], ["<b>7. Written summary</b>", "Give or send a short summary and the signposting sheet.", ""]], 0, ["24%", "46%", "30%"]).replace(/<td class="h"><\/td>/g, '<td style="height:48px"></td>')}
<p class="small" style="margin-top:6px">If the outcome is ‘not met’, explain what you think does explain the difficulties, what support can still be accessed based on needs, and whether to reassess later.</p>` },
  { title: "After your assessment: where to find support", sub: "For the clinician to fill in and give to the person or family. Add local services in the blank rows.", html: `<div class="grid2">
${F("Name and date of assessment", "", 1)}${F("Outcome, in plain words", "", 1)}</div>
${F("What we found: strengths and needs", "", 4)}
${F("What we recommend", "", 4)}
<h2>Useful organisations (UK)</h2>${T(["Who", "What they help with"], [["National Autistic Society", "Information, helplines, local branches, post-diagnosis guidance (autism.org.uk)"], ["ADHD UK and ADHD Foundation", "Information for adults and families about ADHD"], ["SENDIASS / IPSEA / Contact", "Free, independent advice about SEND and education (England)"], ["Access to Work", "Support and funding for adjustments at work (gov.uk/access-to-work)"], ["Citizens Advice", "Benefits, including DLA, PIP and Carer’s Allowance"], ["ND Resources", "Plain-language guides and a community forum (neurodivergentresources.co.uk)"], ["Local: ", ""], ["Local: ", ""]], 0, ["32%", "68%"])}
${F("Your follow-up and who to contact with questions", "", 2)}` },
  { title: "CPD reflection log", sub: "For revalidation, appraisal or HCPC CPD audits. One row per learning activity or reflective case.", html: `
${T(["Date", "Activity or case (anonymised)", "What I learned", "What I will change in practice", "Hours"], 9, 70, ["10%", "24%", "28%", "28%", "10%"])}` },
];

// ---------------------------------------------------------------- Freebies
const calm = [
  { title: "30 calm-down ideas", sub: "Everyone is different. Tick the ones to try, star the ones that work, and cross out any that make things worse.", html: `<div class="grid2"><div>
<h2>Sound</h2>${tick(["Ear defenders or ear plugs", "Favourite song on repeat", "White noise or rain sounds", "Humming", "Complete silence"])}
<h2>Touch and pressure</h2>${tick(["Weighted blanket or lap pad", "Tight hug (if wanted) or self-hug", "Soft toy or fabric", "Fidget toy", "Hood up, or under a blanket"])}
<h2>Movement</h2>${tick(["Jumping or bouncing", "Wall push-ups", "Swinging or rocking", "Walk round the garden or block", "Dancing", "Stimming freely"])}</div><div>
<h2>Sight</h2>${tick(["Dim the lights or wear sunglasses", "Lava lamp or bubble tube", "Watch fish, clouds or a snow globe", "A favourite picture or book"])}
<h2>Taste and smell</h2>${tick(["Crunchy snack", "Cold drink through a straw", "Chewy sweet or chew necklace", "Favourite smell (lavender, orange, a T-shirt)"])}
<h2>Mind and breathing</h2>${tick(["Slow breathing: in for 4, out for 6", "Count things of one colour in the room", "Special interest time", "Drawing or colouring", "A safe, quiet place", "Time with a pet"])}</div></div>
${F("The three that work best for me", "", 2)}` },
  { title: "Break cards", sub: "Cut out, laminate if you can, and keep in a pocket, pencil case or on a key ring. Showing a card is easier than finding words when you are overwhelmed.", html: `<div class="cards">
<div><strong>I need a break</strong><span>Please let me go somewhere quiet</span></div><div><strong>Too loud</strong><span>Can we turn it down or go somewhere quieter?</span></div>
<div><strong>Please give me space</strong><span>I am OK. I just need a few minutes</span></div><div><strong>I need help</strong><span>I can’t find the words right now</span></div>
<div><strong>Fewer words, please</strong><span>Short sentences help me most</span></div><div><strong>Not now, later</strong><span>I can talk about it when I am calm</span></div>
<div><strong>Can I go to my calm place?</strong><span></span></div><div><strong>&nbsp;</strong><span>Make your own card</span></div></div>` },
  { title: "My calm kit", sub: "Put together a small bag or box with things that help. Keep one at home and one for school, work or days out.", html: `<div class="grid2"><div class="box"><h2>Ideas for the kit</h2>${tick(["Ear defenders or loop ear plugs", "Sunglasses or a cap", "Fidget toy", "Something to chew", "A snack and a drink", "Small soft toy or fabric", "Break cards from page 2", "Headphones and a calming playlist", "Small notebook and pen", "Comfort smell on a tissue"])}</div><div>
${F("My kit lives here", "", 2)}${F("Things in my kit", "", 8)}${F("Who knows about my kit?", "teacher, partner, colleague", 2)}</div></div>
<div class="box"><h2>Want more?</h2><p>Our free guides on meltdowns, warning signs and the senses have more ideas and worksheets: neurodivergentresources.co.uk/families/</p></div>` },
];
const proFree = [
  { title: "Assessment appointment checklist", sub: "A quick before, on the day and after checklist for autism and ADHD assessments. Adapt it to your service.", html: `<div class="grid2"><div>
<h2>Two weeks before</h2>${tick(["Consent and referral question confirmed", "Developmental history booked or received", "School, college or employer information requested", "Screening questionnaires sent and returned", "Hearing and vision checks confirmed", "Adjustments asked about (form or call)", "Interpreter or advocate booked if needed", "Plan of the day shared, with photos or names"])}
<h2>On the day</h2>${tick(["Room set up: light, noise, seating, fidgets", "Breaks planned and offered", "Consent and plan explained at the start", "Person’s own views recorded in their words", "Observations noted across tasks", "Risk and safeguarding checked", "What happens next explained before they leave"])}</div><div>
<h2>Afterwards</h2>${tick(["MDT or peer discussion booked", "Differentials and co-occurring conditions considered", "Each criterion linked to evidence", "Feedback appointment booked, with adjustments", "Plain-language summary written", "Recommendations specific for home, school or work", "Signposting given whatever the outcome", "Factual check offered before final report", "GP and referrer informed (with consent)"])}
${F("Notes", "", 5)}</div></div>` },
  { title: "Plain-language outcome summary", sub: "A short summary to give at the end of the feedback appointment, before the full report arrives.", html: `<div class="grid2">
${F("Name", "", 1)}${F("Date", "", 1)}</div>
${F("What we looked at, and why", "", 3)}${F("What we found", "", 4)}${F("Strengths we saw", "", 3)}${F("What happens next", "report date, follow-up, referrals", 3)}${F("Who to contact with questions", "", 2)}
<div class="box"><h2>Want the full toolkit?</h2><p>Our <b>neurodiversity-affirming assessment toolkit</b> has 10 pages: pre-assessment checklist, adjustments form, differential prompts, report quality checklist, affirming language guide, feedback plan, signposting sheet and CPD log. neurodivergentresources.co.uk/printables/</p></div>` },
];

const BUILD = [
  { id: "assessment-ready", label: "printable pack", sheets: assessment, foot: PAID_FOOT },
  { id: "school-send", label: "printable pack", sheets: school, foot: PAID_FOOT },
  { id: "adult-everyday", label: "printable pack", sheets: adult, foot: PAID_FOOT },
  { id: "clinician-toolkit", label: "clinician toolkit", sheets: clinician, foot: PAID_FOOT },
  { id: "calm-starter", label: "free for newsletter readers", sheets: calm, foot: FREE_FOOT },
  { id: "assessment-day-checklist", label: "free for newsletter readers", sheets: proFree, foot: FREE_FOOT },
];

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  const shot = await b.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 1 });
  const only = process.argv[2];
  for (const job of BUILD) {
    if (only && job.id !== only) continue;
    const meta = M[job.id];
    const html = packHtml(meta, job.label, job.sheets, job.foot);
    await p.setContent(html, { waitUntil: "load" });
    await p.pdf({ path: OUT + meta.file, format: "A4", printBackground: true, preferCSSPageSize: true });
    // Preview pictures: the cover and two inside pages, as they print (A4 at 96 dpi, page margins added)
    const n = job.sheets.length;
    const picks = [0, 1, Math.min(n - 1, Math.floor(n / 2) + 1)];
    for (let i = 0; i < picks.length; i++) {
      const single = packHtml(meta, job.label, [job.sheets[picks[i]]], job.foot)
        .replace("@page { size: A4; margin: 13mm 14mm 15mm; }", "@page { size: A4; margin: 0 }")
        .replace("<body>", '<body style="padding:13mm 14mm 15mm;width:210mm;height:297mm;overflow:hidden;background:#fff">')
        .replace(/(\d+) of 1<\/span>/, `${picks[i] + 1} of ${n}</span>`);
      await shot.setContent(single, { waitUntil: "load" });
      await shot.screenshot({ path: PREV + `${job.id}-${i + 1}.jpg`, type: "jpeg", quality: 72, clip: { x: 0, y: 0, width: 794, height: 1123 } });
    }
    console.log("wrote", meta.file, `(${n} pages)`);
  }
  await b.close();
})();
