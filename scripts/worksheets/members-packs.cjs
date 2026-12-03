// Builds the members-only template packs in members-library/ (NOT in site/, so they are never public).
// The deploy uploads members-library/ one folder above public_html, and members.php serves it to members.
// Run: node scripts/worksheets/members-packs.cjs
const fs = require("fs");
const path = require("path");
const { chromium } = require("playwright");
const OUT = path.join(__dirname, "../../members-library/");

const css = `
@page { size: A4; margin: 14mm 14mm 16mm; }
* { box-sizing: border-box; }
body { font-family: Verdana, "DejaVu Sans", sans-serif; color:#1f2b33; font-size:9.8pt; line-height:1.45; margin:0; }
.sheet { break-after: page; }
.sheet:last-child { break-after: auto; }
header { border-bottom:3px solid #2c6a66; padding-bottom:7px; margin-bottom:11px; }
.brand { color:#2c6a66; font-weight:bold; font-size:8.6pt; letter-spacing:.06em; text-transform:uppercase; }
h1 { font-size:17pt; margin:3px 0; font-weight:600; }
.sub { color:#55626a; margin:0; }
h2 { font-size:11.5pt; color:#2c6a66; margin:11px 0 5px; }
p { margin:0 0 6px; }
ul.tips { margin:0 0 6px; padding-left:16px; } ul.tips li { margin-bottom:2px; }
.field { border:1px solid #d6d3c7; border-radius:6px; padding:6px 9px 4px; margin-bottom:8px; break-inside: avoid; }
.field b { display:block; font-size:9.4pt; }
.field .hint { color:#6b767d; font-size:8.4pt; }
.line { border-bottom:1px solid #d6d3c7; height:22px; }
.grid2 { display:grid; grid-template-columns:1fr 1fr; gap:8px; }
table { width:100%; border-collapse:collapse; font-size:8.5pt; }
th, td { border:1px solid #cfccbf; padding:4px 5px; vertical-align:top; text-align:left; }
th { background:#efe7d4; font-weight:bold; }
td.tall { height:60px; } td.mid { height:40px; }
.box { border-radius:8px; padding:7px 10px; margin-bottom:9px; break-inside: avoid; border:2px solid #4b6f99; background:#eef3f9; }
.box.amber { border-color:#c7923a; background:#fbf4e6; }
.box h2 { margin:0 0 3px; }
.letter { border:1px solid #d6d3c7; border-radius:6px; padding:9px 14px; line-height:1.5; font-size:9.4pt; } .letter p { margin-bottom:5px; }
.blank { display:inline-block; min-width:120px; border-bottom:1px solid #9aa3a8; }
.blank.w { min-width:220px; }
.check { list-style:none; padding:0; margin:0 0 6px; columns:2; column-gap:18px; }
.check li { padding-left:20px; position:relative; margin-bottom:4px; break-inside: avoid; }
.check li::before { content:""; position:absolute; left:2px; top:3px; width:10px; height:10px; border:1.4px solid #2c6a66; border-radius:2px; }
.note { font-size:8.2pt; color:#55626a; margin-top:8px; border-top:1px solid #e3e0d6; padding-top:6px; }
`;

const L = (n) => '<div class="line"></div>'.repeat(n);
const head = (title, sub) => `<header><div class="brand">ND Resources Members · template</div><h1>${title}</h1><p class="sub">${sub}</p></header>`;
const foot = `<p class="note">ND Resources Members template, © One Medic Ltd. For personal, family, school or clinical use; please don’t share the file online or sell it. General information, not medical, legal or financial advice.</p>`;
const field = (title, hint, lines) => `<div class="field"><b>${title}</b>${hint ? `<span class="hint">${hint}</span>` : ""}${L(lines)}</div>`;
const rows = (cols, n, cls = "tall") => `<tr>${`<td class="${cls}"></td>`.repeat(cols)}</tr>`.repeat(n);
const B = (w) => `<span class="blank${w ? " w" : ""}">&nbsp;</span>`;

const packs = [
  {
    id: "school-meetings-ehcp",
    title: "School meetings and EHCP pack",
    description: "Meeting prep sheet, one-page profile, a letter asking for an EHC needs assessment, and a meeting notes and actions log.",
    sheets: [
      `<section class="sheet">${head("Before the school meeting", "Fill this in a few days before a SEN review, a meeting with the SENCO, or an annual review. Take it with you, and ask for a copy to be added to the notes.")}
<div class="grid2">${field("Meeting", "who, when, where, and what it is for", 2)}${field("Who I’d like there", "SENCO, class teacher, outside professionals, someone to support me", 2)}</div>
${field("What is going well", "start here: it helps everyone listen", 2)}
${field("My three biggest worries right now", "be specific: what happens, when, and how often", 4)}
${field("What I see at home", "after-school restraint collapse, sleep, eating, refusing school, meltdowns or shutdowns", 3)}
${field("What my child says about school", "their own words if possible, or how they show it", 2)}
<div class="grid2">${field("What I’d like to happen", "support, changes, assessments, referrals", 3)}${field("Evidence I’m bringing", "reports, diary, school reports, letters, photos of work", 3)}</div>
<div class="box"><h2>Tips</h2><ul class="tips"><li>Ask for the plan to say <b>who</b> will do <b>what</b>, <b>how often</b>, and <b>when it will be reviewed</b>.</li><li>Ask for any actions agreed to be written down and sent to you within a week.</li><li>You can ask for a short break, or to finish another day, if the meeting gets too much.</li></ul></div>${foot}</section>`,

      `<section class="sheet">${head("One-page profile: all about me", "A friendly one-page summary for new teachers, supply staff, clubs and professionals. Write it with your child, in their words where you can. Add a photo or drawing in the box.")}
<div style="display:grid;grid-template-columns:150px 1fr;gap:10px"><div class="field" style="height:150px"><b>Photo or drawing</b></div><div>${field("My name, and what I like to be called", "", 1)}${field("People who know me say I am…", "what people like and admire about me", 3)}</div></div>
<div class="grid2">${field("What’s important to me", "interests, people, pets, routines, things I need", 6)}${field("How best to support me", "what helps me learn, feel safe and join in", 6)}
${field("Things that are hard for me", "noise, changes, writing, waiting, crowds, being asked questions in front of others…", 5)}${field("How I show I’m worried or overwhelmed", "and what you can do to help", 5)}
${field("How I communicate best", "talking, writing, pictures, time to answer, fewer words", 3)}${field("Please don’t…", "things that make it worse", 3)}</div>
${field("Written by, and date to update", "", 1)}${foot}</section>`,

      `<section class="sheet">${head("Letter: asking for an EHC needs assessment", "In England, a parent or carer (or a young person aged 16 to 25) can ask the local authority directly for an Education, Health and Care (EHC) needs assessment. You don’t need the school’s agreement. Fill in the gaps, add your own details, and keep a copy.")}
<div class="letter">
<p>To: Special Educational Needs team, ${B(1)} Council<br>Email or address: ${B(1)}</p>
<p>Date: ${B()}</p>
<p><b>Request for an Education, Health and Care needs assessment for ${B(1)}, date of birth ${B()}</b></p>
<p>I am the parent/carer of ${B(1)}, who attends ${B(1)} (school or setting). I am writing to ask the council to carry out an EHC needs assessment under section 36 of the Children and Families Act 2014.</p>
<p>I believe ${B()} has, or may have, special educational needs, and may need special educational provision to be made through an EHC plan. In particular:</p>
<p>• Their needs: ${B(1)} ${B(1)}<br>${B(1)} ${B(1)}</p>
<p>• Support already tried, and what happened: ${B(1)} ${B(1)}<br>${B(1)} ${B(1)}</p>
<p>• The impact on their learning, wellbeing and attendance: ${B(1)} ${B(1)}<br>${B(1)} ${B(1)}</p>
<p>I have attached: ${B(1)} ${B(1)} (for example, school reports, professional reports, a diary).</p>
<p>Please confirm you have received this request. I understand the council must tell me within 6 weeks whether it will carry out an assessment, and that if it decides not to, I can appeal to the SEND Tribunal.</p>
<p>Yours sincerely,<br><br>${B(1)} (name) &nbsp; Phone: ${B()} &nbsp; Email: ${B(1)}</p>
</div>
<div class="box amber"><h2>Good to know</h2><ul class="tips"><li>Send it by email if you can, so you have the date. The 6-week deadline starts when the council receives it.</li><li>Your child does not need a diagnosis for you to ask.</li><li>Free, independent help: your local SENDIASS service, IPSEA and Contact (for families with disabled children).</li><li>Wales, Scotland and Northern Ireland have different systems (ALN, ASN and SEN). Ask your local advice service.</li></ul></div>${foot}</section>`,

      `<section class="sheet">${head("Meeting notes and actions log", "Fill this in during or straight after each meeting. Keep every sheet together, so you can see what was promised and whether it happened.")}
<div class="grid2">${field("Date and type of meeting", "", 1)}${field("Who was there", "names and roles", 1)}</div>
${field("Main points discussed", "", 5)}
<h2>Actions agreed</h2>
<table><thead><tr><th style="width:38%">What will happen</th><th style="width:18%">Who</th><th style="width:16%">By when</th><th style="width:28%">Done? (date and notes)</th></tr></thead><tbody>${rows(4, 6, "mid")}</tbody></table>
<div class="grid2" style="margin-top:8px">${field("Things I disagreed with, or that were left out", "", 3)}${field("Next meeting or review date", "and what to bring", 3)}</div>
<div class="box"><h2>After the meeting</h2><p>Send a short, friendly email the same week: “Thank you for meeting with me today. To check we have the same understanding, we agreed…” This gives you a written record.</p></div>${foot}</section>`,
    ],
  },
  {
    id: "appointment-assessment-prep",
    title: "Appointment and assessment prep pack",
    description: "For adults and parents: what to say to the GP, a traits and examples log, childhood history prompts and questions to ask.",
    sheets: [
      `<section class="sheet">${head("Getting ready for the GP appointment", "For asking about an autism or ADHD assessment, for yourself or your child. GP appointments are short, so put the most important things first. You can hand this sheet to the GP.")}
${field("Why I’m here, in one sentence", "for example: “I’d like to be referred for an ADHD assessment for me.”", 2)}
${field("The three main reasons I think this", "the clearest examples, with how often they happen", 5)}
${field("How it affects everyday life", "work or school, relationships, money, home, health, mood, sleep", 4)}
<div class="grid2">${field("What I’ve already tried", "", 3)}${field("Others who have noticed", "family, school, partner, employer", 3)}
${field("Other health things to mention", "anxiety, depression, sleep, medicines, family history of autism or ADHD", 3)}${field("What I’d like from today", "a referral, a questionnaire, a follow-up date, a letter", 3)}</div>
<div class="box"><h2>Good to know</h2><ul class="tips"><li>Ask for a double appointment, or the first or last slot of the day, if you need it quieter.</li><li>In England you may be able to choose where you are referred (“Right to Choose”). Ask your GP about it.</li><li>You can bring someone with you, or ask for a phone or online appointment if that is easier.</li></ul></div>${foot}</section>`,

      `<section class="sheet">${head("Traits and examples log", "Over 2 to 4 weeks, write down real examples as they happen. Specific examples help clinicians more than general statements. Write what happened, not a label.")}
<table><thead><tr><th style="width:20%">Area</th><th style="width:44%">Example (what happened, where, when)</th><th style="width:20%">How often?</th><th style="width:16%">Impact (low, medium, high)</th></tr></thead><tbody>
${[["Communication and social", "conversations, friendships, misunderstandings, masking"], ["Sensory", "noise, light, touch, smells, food, clothes"], ["Routines and change", "plans changing, transitions, need for sameness"], ["Interests", "intense focus, deep interests"], ["Attention and focus", "losing things, drifting off, finishing tasks"], ["Restlessness and impulsivity", "fidgeting, interrupting, spending, risk-taking"], ["Organisation and time", "lateness, deadlines, planning, paperwork"], ["Emotions", "overwhelm, meltdowns, shutdowns, rejection sensitivity"], ["Sleep, eating, energy", "falling asleep, burnout, forgetting to eat"]].map(([a, h]) => `<tr><td class="mid"><b>${a}</b><br><span style="color:#6b767d;font-size:7.8pt">${h}</span></td><td></td><td></td><td></td></tr>`).join("")}
</tbody></table>${foot}</section>`,

      `<section class="sheet">${head("Childhood history prompts", "Assessments for adults and children usually ask about early development and childhood. Ask parents, older relatives or teachers if you can. Old school reports, baby books and photos can help. It’s fine to leave gaps.")}
<div class="grid2">${field("Early years (0 to 5)", "talking, play, feeding, sleep, reactions to noise or change, how they were with other children", 6)}${field("Primary school", "friendships, playtimes, learning, behaviour, what teachers said in reports", 6)}
${field("Secondary school", "friendships, bullying, organisation, homework, attendance, exams", 6)}${field("Home life as a child", "routines, meltdowns, special interests, food, clothes, hobbies", 6)}
${field("Things other people said about me", "“in a world of their own”, “too sensitive”, “never sits still”, “bright but lazy”", 4)}${field("Who I could ask, and what records I have", "", 4)}</div>${foot}</section>`,

      `<section class="sheet">${head("Questions to ask, and notes from the appointment", "Tick the questions you want to ask. Write the answers on the right, or ask the clinician to write them down.")}
<div class="grid2"><div><h2>Questions to ask</h2><ul class="check" style="columns:1">
<li>What are the next steps, and when will I hear?</li><li>How long is the waiting list, and where?</li><li>Can I choose where I am referred?</li><li>Will I need to fill in questionnaires? Who else will you ask?</li><li>Can someone who knew me as a child take part?</li><li>What support can I get while I wait?</li><li>Can you write this in a letter for school or work?</li><li>Who do I contact if things get worse meanwhile?</li><li>${B(1)}</li><li>${B(1)}</li></ul></div>
<div>${field("Answers and notes", "", 14)}</div></div>
<div class="grid2">${field("What was agreed", "", 3)}${field("Follow-up date, contacts and reference numbers", "", 3)}</div>${foot}</section>`,
    ],
  },
  {
    id: "benefits-evidence-diary",
    title: "Benefits evidence diary pack",
    description: "A day-by-day diary and a ‘hard day’ sheet to gather evidence for PIP or DLA, plus a checklist of what to send.",
    sheets: [
      `<section class="sheet">${head("Daily help diary", "Keep this for 1 to 2 weeks before filling in a PIP or DLA form. Write down the help needed with each activity, even help you are used to giving or getting. It shows what a real week looks like.")}
<div class="box"><p style="margin:0"><b>Remember:</b> the DWP looks at whether someone can do an activity <b>safely</b>, <b>to a good enough standard</b>, <b>as often as needed</b> and <b>in a reasonable time</b>. Write down prompting, reminding, supervision, encouragement and calming, not just physical help. For DLA (children under 16), describe the help needed <b>compared with a child the same age</b> without a disability.</p></div>
<table><thead><tr><th style="width:11%">Day and time</th><th style="width:19%">Activity (eating, washing, dressing, going out, talking to people, money, medicines, sleep…)</th><th style="width:24%">What happened</th><th style="width:22%">Help needed, from whom, and how long it took</th><th style="width:24%">What would have happened without help?</th></tr></thead><tbody>${rows(5, 8, "tall")}</tbody></table>${foot}</section>`,

      `<section class="sheet">${head("A hard day, from start to finish", "Describe one typical hard day in detail, hour by hour. Then say how many days a week are like this. Forms often ask about what happens on more than half of days, so this matters.")}
<table><thead><tr><th style="width:14%">Time</th><th>What happens, and the help needed</th></tr></thead><tbody>
${["Waking up", "Washing and dressing", "Breakfast", "Getting out of the house", "Morning", "Lunch", "Afternoon", "Evening meal", "Evening", "Bedtime", "Night"].map((t) => `<tr><td class="mid"><b>${t}</b></td><td></td></tr>`).join("")}</tbody></table>
<div class="grid2" style="margin-top:8px">${field("How many days a week are like this?", "", 1)}${field("What makes a day harder", "changes, appointments, school, noise, tiredness", 1)}</div>${foot}</section>`,

      `<section class="sheet">${head("What to send: evidence checklist", "You don’t need everything on this list. Send copies, never originals, and write the person’s name and National Insurance number (or the child’s name and date of birth) on every page.")}
<h2>Helpful evidence</h2><ul class="check">
<li>Diagnosis letter or assessment report</li><li>Letters from GP, consultant or specialist nurse</li><li>Reports from OT, speech and language therapy, psychology</li><li>EHC plan, SEN support plan or school report</li><li>Letter from the SENCO or class teacher</li><li>Medicines list (from the GP or pharmacy)</li><li>Your daily help diary</li><li>Your hard day description</li><li>Letter from a carer, relative or friend who helps</li><li>Letters from social care, Access to Work or an employer</li><li>Records of meltdowns, incidents or exclusions</li><li>Anything showing support you already get</li></ul>
<h2>Before you send it</h2><ul class="check" style="columns:1"><li>Answer every question, even if the answer seems obvious. Explain what happens on bad days as well as good ones.</li><li>Keep a full copy of the form and evidence.</li><li>Send it by the deadline, or ask for more time before it passes.</li><li>Ask for a phone or video assessment, or extra time, if that would help (a reasonable adjustment).</li></ul>
<div class="box amber"><h2>Free help</h2><p style="margin:0">Citizens Advice, Contact (for families with disabled children), Scope and local welfare rights services can help with forms and appeals. In Scotland, Adult Disability Payment and Child Disability Payment replace PIP and DLA.</p></div>${foot}</section>`,

      `<section class="sheet">${head("Asking a professional for a supporting letter", "Give a copy of this sheet to a GP, teacher, therapist or support worker. A short letter that describes everyday impact is often more useful than a long medical report.")}
${field("Letter is for", "name, date of birth, and what it is for (PIP, DLA, appeal, mandatory reconsideration)", 2)}
${field("Deadline", "", 1)}
<div class="box"><h2>Please could your letter include</h2><ul class="tips"><li>How long you have known them, and in what role.</li><li>Their diagnoses or conditions, and any medicines or therapy.</li><li>What you have seen yourself: the help they need with daily activities, communicating, being around other people, going out or planning a journey.</li><li>How often they need this help, and what happens without it (risks to safety, distress, things not done).</li><li>Whether their needs are likely to last at least 12 months.</li></ul></div>
${field("Examples you could mention", "the person or parent fills this in", 6)}
${field("Contact details for the letter", "", 2)}${foot}</section>`,
    ],
  },
];

const page = (title, body) => `<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><title>${title}</title><style>${css}</style></head><body>${body}</body></html>`;

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const libFile = path.join(OUT, "library.json");
  const lib = fs.existsSync(libFile) ? JSON.parse(fs.readFileSync(libFile, "utf8")) : { qa: {}, packs: [] };
  const b = await chromium.launch();
  const p = await b.newPage();
  for (const pk of packs) {
    await p.setContent(page(pk.title, pk.sheets.join("")), { waitUntil: "load" });
    const file = `${pk.id}.pdf`;
    const buf = await p.pdf({ path: OUT + file, format: "A4", printBackground: true, preferCSSPageSize: true });
    const pages = (buf.toString("latin1").match(/\/Type\s*\/Page[^s]/g) || []).length;
    const old = lib.packs.find((x) => x.id === pk.id);
    const entry = { id: pk.id, title: pk.title, description: pk.description, file, pages, added: old ? old.added : new Date().toISOString().slice(0, 10) };
    lib.packs = lib.packs.filter((x) => x.id !== pk.id).concat(entry);
    console.log("wrote", file, pages, "pages");
  }
  fs.writeFileSync(libFile, JSON.stringify(lib, null, 2) + "\n");
  await b.close();
})();
