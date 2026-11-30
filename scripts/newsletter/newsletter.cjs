// ND Resources newsletter: turns an issue file (newsletters/YYYY-MM-DD.json) into Brevo email campaigns.
// Issue files live in newsletters/ (see newsletters/README.md).
//
//   node scripts/newsletter/newsletter.cjs preview <issue.json> <outdir>   write each edition as HTML (no Brevo needed)
//   node scripts/newsletter/newsletter.cjs draft <issue.json>              create or update the Brevo drafts and email a test copy
//   node scripts/newsletter/newsletter.cjs send <YYYY-MM-DD> [when]        send that issue's drafts now, or schedule them (when = ISO time)
//
// Needs BREVO_API_KEY (Brevo key with Contacts + Email campaigns + Transactional email). Never sends to subscribers
// except through "send", which only runs when someone starts it by hand (Elina's approval).
"use strict";
const fs = require("fs");
const path = require("path");

const SITE = "https://www.neurodivergentresources.co.uk";
const SENDER = { name: "ND Resources", email: "hello@neurodivergentresources.co.uk" };
const TEST_TO = process.env.NEWSLETTER_TEST_EMAIL || "hello@neurodivergentresources.co.uk"; // forwards to Elina
const LISTS = {
  family: "ND Resources newsletter: Families and everyday life",
  pro: "ND Resources newsletter: Professionals",
};
const LABEL = { family: "Families", pro: "Professionals" };

const esc = (s) => String(s ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const abs = (u) => (/^https?:/.test(u) ? u : SITE + (u.startsWith("/") ? u : "/" + u));
// Allow <strong>, <em> and links in text written in the issue file; escape everything else
const rich = (s) => esc(s).replace(/&lt;(\/?)(strong|em)&gt;/g, "<$1$2>").replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, (m, t, u) => `<a href="${esc(abs(u))}" style="color:#2c6a66">${t}</a>`);

function render(issue, key) {
  const e = issue.editions[key];
  const card = (it) => `
<tr><td style="padding:0 0 22px">
  ${it.image ? `<a href="${esc(abs(it.url))}"><img src="${esc(abs(it.image))}" width="516" alt="" style="display:block;width:100%;max-width:516px;height:auto;border-radius:10px;border:1px solid #d6d3c7"></a>` : ""}
  <p style="margin:${it.image ? "12px" : "0"} 0 4px;font-size:18px;line-height:1.35;font-weight:bold"><a href="${esc(abs(it.url))}" style="color:#1f2b33;text-decoration:none">${esc(it.title)}</a></p>
  <p style="margin:0 0 6px;color:#3d4a52">${rich(it.text)}</p>
  <p style="margin:0"><a href="${esc(abs(it.url))}" style="color:#2c6a66;font-weight:bold">${esc(it.cta || "Read more")} &rarr;</a></p>
</td></tr>`;
  const section = (s) => `
<tr><td style="padding:8px 0 12px"><p style="margin:0;font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:#55626a;font-weight:bold">${esc(s.heading)}</p></td></tr>
${s.intro ? `<tr><td style="padding:0 0 14px"><p style="margin:0">${rich(s.intro)}</p></td></tr>` : ""}
${s.items.map(card).join("")}`;
  return `<!doctype html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${esc(e.subject)}</title></head>
<body style="margin:0;padding:0;background:#f5f4ef">
<span style="display:none;font-size:1px;color:#f5f4ef;max-height:0;overflow:hidden">${esc(e.preheader || "")}</span>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#f5f4ef"><tr><td align="center" style="padding:24px 12px">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:600px;font-family:Verdana,'Segoe UI',Arial,sans-serif;font-size:16px;line-height:1.6;color:#1f2b33">
  <tr><td style="padding:0 4px 16px"><a href="${SITE}/" style="font-size:20px;font-weight:bold;color:#2c6a66;text-decoration:none">ND Resources</a>
    <span style="float:right;font-size:13px;color:#55626a;line-height:30px">${esc(e.kicker || "")}</span></td></tr>
  <tr><td style="background:#fffefa;border:1px solid #d6d3c7;border-radius:14px;padding:24px 22px">
    <table role="presentation" width="100%" cellpadding="0" cellspacing="0">
      <tr><td style="padding:0 0 10px"><h1 style="margin:0;font-size:24px;line-height:1.3;color:#1f2b33">${esc(e.heading || e.subject)}</h1></td></tr>
      ${(e.intro || []).map((p) => `<tr><td style="padding:0 0 12px"><p style="margin:0">${rich(p)}</p></td></tr>`).join("")}
      <tr><td style="padding:6px 0 10px"><hr style="border:0;border-top:1px solid #d6d3c7;margin:0"></td></tr>
      ${e.sections.map(section).join("")}
      ${e.closing ? `<tr><td style="padding:4px 0 0"><p style="margin:0 0 12px">${rich(e.closing)}</p><p style="margin:0">Warm wishes,<br>ND Resources</p></td></tr>` : ""}
    </table>
  </td></tr>
  <tr><td style="padding:16px 6px 0;font-size:13px;line-height:1.55;color:#55626a">
    <p style="margin:0 0 8px">This is general information, not medical advice. If you are worried about yourself or someone you care for, talk to your GP. In a crisis, call NHS 111, Samaritans on 116 123, or 999.</p>
    <p style="margin:0 0 8px">Some book links are Amazon affiliate links: as an Amazon Associate we earn from qualifying purchases, at no extra cost to you.</p>
    <p style="margin:0 0 8px">You are getting this because you signed up at neurodivergentresources.co.uk. <a href="{{ unsubscribe }}" style="color:#55626a">Unsubscribe</a> &middot; <a href="${SITE}/privacy/#newsletter" style="color:#55626a">Privacy notice</a></p>
    <p style="margin:0">One Medic Ltd, trading as ND Resources. ICO registration ZB860289.</p>
  </td></tr>
</table></td></tr></table></body></html>`;
}

async function api(method, p, body) {
  const key = process.env.BREVO_API_KEY;
  if (!key) throw new Error("BREVO_API_KEY is not set");
  const r = await fetch("https://api.brevo.com/v3" + p, { method, headers: { "api-key": key, accept: "application/json", "content-type": "application/json" }, body: body ? JSON.stringify(body) : undefined });
  const text = await r.text();
  if (!r.ok) {
    const hint = r.status === 401 ? " (the Brevo key needs the 'Email campaigns: All' permission)" : "";
    throw new Error(`Brevo ${method} ${p} answered ${r.status}${hint}: ${text.slice(0, 300)}`);
  }
  return text ? JSON.parse(text) : {};
}
async function listIds() {
  const out = {};
  for (let off = 0; off < 500; off += 50) {
    const r = await api("GET", `/contacts/lists?limit=50&offset=${off}`);
    for (const l of r.lists || []) for (const [k, n] of Object.entries(LISTS)) if (l.name === n) out[k] = l.id;
    if ((r.lists || []).length < 50) break;
  }
  return out;
}
const TEST_LIST = "ND Resources newsletter: Test copies (hello@ only)";
async function ensureTestList(siblingId) {
  for (let off = 0; off < 500; off += 50) {
    const r = await api("GET", `/contacts/lists?limit=50&offset=${off}`);
    const hit = (r.lists || []).find((l) => l.name === TEST_LIST);
    if (hit) return hit.id;
    if ((r.lists || []).length < 50) break;
  }
  const folderId = (await api("GET", `/contacts/lists/${siblingId}`)).folderId;
  return (await api("POST", "/contacts/lists", { name: TEST_LIST, folderId })).id;
}
const campaignName = (date, key) => `ND Resources newsletter ${date} (${LABEL[key]})`;
async function findCampaigns(date) {
  const found = {};
  for (let off = 0; off < 1000; off += 100) {
    const r = await api("GET", `/emailCampaigns?limit=100&offset=${off}&excludeHtmlContent=true`);
    for (const c of r.campaigns || []) for (const k of Object.keys(LISTS)) if (c.name === campaignName(date, k)) found[k] = c;
    if ((r.campaigns || []).length < 100) break;
  }
  return found;
}

async function draft(file) {
  const issue = JSON.parse(fs.readFileSync(file, "utf8"));
  const lists = await listIds();
  const existing = await findCampaigns(issue.date);
  // Test copies go to hello@ (forwarded to Elina). Brevo only sends tests to contacts that are on a list,
  // so keep hello@ on a small "Test copies" list (in the same folder; never sent a real campaign).
  const testList = await ensureTestList(lists.family);
  await api("POST", "/contacts", { email: TEST_TO, listIds: [testList], updateEnabled: true });
  for (const key of Object.keys(issue.editions)) {
    if (!lists[key]) throw new Error("Brevo list not found: " + LISTS[key]);
    const e = issue.editions[key];
    const body = { name: campaignName(issue.date, key), subject: e.subject, previewText: e.preheader || "", sender: SENDER, replyTo: SENDER.email, htmlContent: render(issue, key), recipients: { listIds: [lists[key]] }, inlineImageActivation: false, mirrorActive: true };
    let id;
    const old = existing[key];
    if (old && old.status !== "draft") { console.log(`${body.name}: already ${old.status}, left alone`); continue; }
    if (old) { await api("PUT", `/emailCampaigns/${old.id}`, body); id = old.id; console.log(`Updated draft ${id}: ${body.name}`); }
    else { id = (await api("POST", "/emailCampaigns", body)).id; console.log(`Created draft ${id}: ${body.name}`); }
    await api("POST", `/emailCampaigns/${id}/sendTest`, { emailTo: [TEST_TO] });
    console.log(`Test copy sent to ${TEST_TO.replace(/^(.).*@/, "$1…@")}`);
  }
}

async function send(date, when) {
  const found = await findCampaigns(date);
  if (!Object.keys(found).length) throw new Error("No campaigns found for " + date);
  for (const [key, c] of Object.entries(found)) {
    if (c.status !== "draft") { console.log(`${c.name}: already ${c.status}`); continue; }
    if (when) { await api("PUT", `/emailCampaigns/${c.id}`, { scheduledAt: new Date(when).toISOString() }); console.log(`Scheduled ${c.name} for ${when}`); }
    else { await api("POST", `/emailCampaigns/${c.id}/sendNow`); console.log(`Sending ${c.name} now`); }
  }
}

(async () => {
  const [cmd, a, b] = process.argv.slice(2);
  if (cmd === "preview") {
    const issue = JSON.parse(fs.readFileSync(a, "utf8"));
    fs.mkdirSync(b, { recursive: true });
    for (const key of Object.keys(issue.editions)) fs.writeFileSync(path.join(b, `${issue.date}-${key}.html`), render(issue, key));
    console.log("Previews written to " + b);
  } else if (cmd === "draft") await draft(a);
  else if (cmd === "send") await send(a, b);
  else { console.log("Usage: preview <issue.json> <outdir> | draft <issue.json> | send <date> [when]"); process.exit(1); }
})().catch((e) => { console.error(e.message); process.exit(1); });
