#!/usr/bin/env node
// ND Resources admin reports, emailed to hello@ (which forwards to Elina) through Brevo.
//   node scripts/reports/report.cjs weekly  <stats-dir>   Monday: visitors, top pages, where people came from, shop clicks
//   node scripts/reports/report.cjs monthly <stats-dir>   1st of the month: last month's totals, Awin earnings and
//                                                         programmes to chase, Amazon reminders, product photos, directory upkeep
// Add --preview to write the email to reports-preview.html instead of sending it.
// <stats-dir> holds the day files (YYYY-MM-DD.tsv) that site/hit.php writes on the server.
// Env: BREVO_API_KEY (to send), AWIN_API_TOKEN (optional, Awin > Account > API credentials), AMAZON_CREATORS_READY (optional, "1" once Creators API keys are saved).

const fs = require("fs");
const path = require("path");
const { execSync } = require("child_process");

const ROOT = path.join(__dirname, "..", "..");
const SITE = "https://www.neurodivergentresources.co.uk";
const TO = { email: "hello@neurodivergentresources.co.uk", name: "ND Resources" };
const SENDER = { email: "hello@neurodivergentresources.co.uk", name: "ND Resources reports" };
const AWIN_PUBLISHER = "3169527";
const TZ = "Europe/London";

const [mode = "weekly", statsDir = "site-stats"] = process.argv.slice(2).filter((a) => !a.startsWith("--"));
const preview = process.argv.includes("--preview");

// ---------- dates ----------
const ymd = (d) => new Intl.DateTimeFormat("en-CA", { timeZone: TZ, year: "numeric", month: "2-digit", day: "2-digit" }).format(d);
const addDays = (s, n) => { const d = new Date(s + "T12:00:00Z"); d.setUTCDate(d.getUTCDate() + n); return d.toISOString().slice(0, 10); };
const nice = (s) => new Date(s + "T12:00:00Z").toLocaleDateString("en-GB", { day: "numeric", month: "long", timeZone: "UTC" });
const monthName = (s) => new Date(s + "T12:00:00Z").toLocaleDateString("en-GB", { month: "long", year: "numeric", timeZone: "UTC" });
const today = ymd(new Date());
function range(from, to) { const out = []; for (let d = from; d <= to; d = addDays(d, 1)) out.push(d); return out; }

// ---------- data ----------
function readDays(days) {
  const rows = [];
  for (const day of days) {
    const f = path.join(statsDir, day + ".tsv");
    if (!fs.existsSync(f)) continue;
    for (const line of fs.readFileSync(f, "utf8").split("\n")) {
      if (!line) continue;
      const [time, kind, p, ref, dev, visitor, shop, item, utm] = line.split("\t");
      rows.push({ day, time, kind, path: p, ref, dev, visitor: day + visitor, shop, item, utm });
    }
  }
  return rows;
}
const products = JSON.parse(fs.readFileSync(path.join(ROOT, "site/products.json"), "utf8"));
const guides = JSON.parse(fs.readFileSync(path.join(ROOT, "site/guides.json"), "utf8"));
const news = JSON.parse(fs.readFileSync(path.join(ROOT, "site/news.json"), "utf8"));
function itemTitle(shop, item) {
  if (!item) return shop;
  for (const p of products) for (const b of p.buy || []) if (b.url && (b.url.includes(item) || b.url.includes(item.toLowerCase()))) return p.title;
  return shop + item;
}
function pageTitle(p) {
  const parts = p.replace(/^\/|\/$/g, "").split("/");
  if (!parts[0]) return "Home";
  const g = guides.find((x) => x.id === decodeURIComponent(parts[parts.length - 1]) && x.parent === parts[0]);
  if (g) return g.title;
  const n = news.find((x) => parts[0] === "news" && x.id === parts[1]);
  if (n) return "News: " + n.title;
  if (parts[0] === "books" || parts[0] === "products") { const pr = products.find((x) => x.id === parts[1]); if (pr) return pr.title; }
  return p;
}
function summarise(rows) {
  const views = rows.filter((r) => r.kind === "v");
  const clicks = rows.filter((r) => r.kind === "c");
  const count = (arr, key) => { const m = new Map(); for (const r of arr) { const k = key(r); if (k) m.set(k, (m.get(k) || 0) + 1); } return [...m].sort((a, b) => b[1] - a[1]); };
  const isAmazon = (r) => /amazon\.|amzn\.|link\.amazon/.test(r.shop);
  return {
    views: views.length,
    visitors: new Set(views.map((r) => r.visitor)).size,
    phone: views.length ? Math.round((100 * views.filter((r) => r.dev === "m").length) / views.length) : 0,
    pages: count(views, (r) => r.path),
    sources: count(views, (r) => r.utm ? r.utm + " (tagged link)" : r.ref ? r.ref.replace(/^(m|l|lm)\./, "") : ""),
    direct: views.filter((r) => !r.ref && !r.utm).length,
    clicks: clicks.length,
    amazon: clicks.filter(isAmazon).length,
    shopItems: count(clicks.filter(isAmazon), (r) => itemTitle("", r.item)),
    otherLinks: count(clicks.filter((r) => !isAmazon(r)), (r) => r.shop),
    clickPages: count(clicks.filter(isAmazon), (r) => r.path),
  };
}

// ---------- email html ----------
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
const fmt = (n) => Number(n).toLocaleString("en-GB");
function change(now, before) {
  if (!before) return now ? "" : "";
  const pc = Math.round(((now - before) / before) * 100);
  return pc === 0 ? " (same as before)" : ` (${pc > 0 ? "up" : "down"} ${Math.abs(pc)}% on the week before)`;
}
const table = (rows, head, n = 10) => rows.length ? `<table role="presentation" style="border-collapse:collapse;width:100%;margin:0 0 18px">${head ? `<tr><th style="text-align:left;padding:6px 8px;border-bottom:2px solid #d6d3c7">${head[0]}</th><th style="text-align:right;padding:6px 8px;border-bottom:2px solid #d6d3c7">${head[1]}</th></tr>` : ""}${rows.slice(0, n).map(([k, v]) => `<tr><td style="padding:6px 8px;border-bottom:1px solid #eae8df">${k}</td><td style="text-align:right;padding:6px 8px;border-bottom:1px solid #eae8df">${fmt(v)}</td></tr>`).join("")}</table>` : `<p style="color:#55626a">Nothing yet.</p>`;
const h2 = (t) => `<h2 style="font:600 19px Verdana,sans-serif;margin:28px 0 8px;color:#2c6a66">${t}</h2>`;
const p = (t) => `<p style="margin:0 0 12px">${t}</p>`;
const ul = (items) => items.length ? `<ul style="margin:0 0 14px;padding-left:20px">${items.map((i) => `<li style="margin:0 0 6px">${i}</li>`).join("")}</ul>` : "";
const link = (u, t) => `<a href="${esc(u)}" style="color:#2c6a66">${esc(t || u)}</a>`;
function wrap(title, body) {
  return `<!doctype html><html lang="en-GB"><body style="margin:0;background:#f5f4ef"><div style="max-width:640px;margin:0 auto;padding:24px 16px;font:16px/1.55 Verdana,sans-serif;color:#1f2b33">
<p style="font:600 14px Verdana,sans-serif;color:#2c6a66;text-transform:uppercase;letter-spacing:.05em;margin:0">ND Resources</p>
<h1 style="font:600 24px Verdana,sans-serif;margin:6px 0 16px">${esc(title)}</h1>${body}
<p style="color:#55626a;font-size:13px;margin-top:30px">Sent automatically by the site's GitHub reports workflow. Counts come from our own cookie-free counter, so they will be a little lower than Google's or SiteGround's figures (people with tracking protection and all bots are left out).</p></div></body></html>`;
}

// ---------- what went live ----------
function liveSince(from) {
  const out = [];
  try {
    for (const n of news) if (n.status === "published" && n.date >= from) out.push(`News: ${link(`${SITE}/news/${n.id}/`, n.title)}`);
    const log = execSync(`git log --since="${from}T00:00:00" --format=%s origin/main -- site/guides.json`, { cwd: ROOT, encoding: "utf8" });
    for (const s of [...new Set(log.split("\n").filter((l) => /^(Add|Write)\b.*guide/i.test(l)))]) out.push(`Guide work: ${esc(s.replace(/ \(#\d+\)$/, ""))}`);
  } catch (e) { /* history not available */ }
  return out;
}

// ---------- directory ----------
async function directory() {
  try {
    const r = await fetch(`${SITE}/directory-listings.json?r=${Date.now()}`);
    const d = await r.json();
    const ls = d.listings || [];
    const tiers = {};
    for (const l of ls) tiers[l.tier || "basic"] = (tiers[l.tier || "basic"] || 0) + 1;
    return { ls, tiers };
  } catch (e) { return { ls: [], tiers: {} }; }
}

// ---------- Awin ----------
async function awin(from, to) {
  const token = process.env.AWIN_API_TOKEN;
  if (!token) return null;
  const get = async (u) => { const r = await fetch("https://api.awin.com" + u, { headers: { Authorization: "Bearer " + token } }); if (!r.ok) throw new Error(`Awin ${r.status} for ${u}`); return r.json(); };
  const out = { pending: [], joined: [], rejected: [], money: {}, error: "" };
  try {
    for (const rel of ["pending", "joined", "rejected"]) out[rel] = (await get(`/publishers/${AWIN_PUBLISHER}/programmes?relationship=${rel}&countryCode=GB`)).map((x) => x.name || x.programmeName || String(x.id));
    const tx = await get(`/publishers/${AWIN_PUBLISHER}/transactions/?startDate=${from}T00:00:00&endDate=${to}T23:59:59&timezone=Europe/London&dateType=transaction`);
    for (const t of tx) { const s = t.commissionStatus || "pending"; out.money[s] = (out.money[s] || 0) + Number((t.commissionAmount || {}).amount || 0); }
    out.sales = tx.length;
  } catch (e) { out.error = e.message; }
  return out;
}

// ---------- reports ----------
async function weekly() {
  const end = addDays(today, -1); // Sunday
  const start = addDays(end, -6);
  const now = summarise(readDays(range(start, end)));
  const before = summarise(readDays(range(addDays(start, -7), addDays(start, -1))));
  const dir = await directory();
  const live = liveSince(start);
  const body =
    p(`Week of ${nice(start)} to ${nice(end)}.`) +
    h2("At a glance") +
    ul([
      `<strong>${fmt(now.visitors)}</strong> visitors${change(now.visitors, before.visitors)}`,
      `<strong>${fmt(now.views)}</strong> page views${change(now.views, before.views)}`,
      `<strong>${fmt(now.amazon)}</strong> clicks to Amazon${change(now.amazon, before.amazon)}`,
      `${now.phone}% of visits were on a phone`,
      `${fmt(dir.ls.length)} clinicians listed in Find a clinician` + (dir.ls.length ? ` (${Object.entries(dir.tiers).map(([t, n]) => `${n} ${t}`).join(", ")})` : ""),
    ]) +
    h2("Most visited pages") + table(now.pages.map(([k, v]) => [link(SITE + k, pageTitle(k)), v]), ["Page", "Views"]) +
    h2("Where visitors came from") + table(now.sources.concat(now.direct ? [["Typed the address, bookmark or app (no referrer)", now.direct]] : []).sort((a, b) => b[1] - a[1]), ["Source", "Visits"], 8) +
    h2("Most clicked on Amazon") + table(now.shopItems.map(([k, v]) => [esc(k), v]), ["Item", "Clicks"]) +
    (now.clickPages.length ? h2("Pages that sent people to Amazon") + table(now.clickPages.map(([k, v]) => [link(SITE + k, pageTitle(k)), v]), ["Page", "Clicks"], 5) : "") +
    (now.otherLinks.length ? h2("Other links clicked") + table(now.otherLinks.map(([k, v]) => [esc(k), v]), ["Website", "Clicks"], 6) : "") +
    (live.length ? h2("Went live this week") + ul(live) : "");
  return { subject: `Weekly stats: ${fmt(now.visitors)} visitors, ${fmt(now.amazon)} Amazon clicks (w/c ${nice(start)})`, html: wrap("Your weekly website stats", body) };
}

async function monthly() {
  const first = today.slice(0, 8) + "01";
  const end = addDays(first, -1);
  const start = end.slice(0, 8) + "01";
  const now = summarise(readDays(range(start, end)));
  const aw = await awin(start, end);
  const dir = await directory();
  const drawn = products.filter((x) => x.kind === "product" && !fs.existsSync(path.join(ROOT, "site/images", x.id + ".jpg")));
  const yearAgo = new Date(start + "T12:00:00Z"); yearAgo.setUTCMonth(yearAgo.getUTCMonth() - 11);
  const recheck = dir.ls.filter((l) => l.checked && new Date(l.checked + " 1") <= yearAgo);
  const money = (n) => "£" + n.toFixed(2);

  let awinHtml;
  if (!aw) awinHtml = p("Awin isn't connected to this report yet, so it can't show your earnings or which shops are still pending. To connect it: in Awin go to your account menu, then <strong>API credentials</strong>, copy the token, and add it in GitHub as a repository secret called <strong>AWIN_API_TOKEN</strong>. Until then, please check by hand: " + link("https://ui.awin.com/", "Awin dashboard") + ".");
  else if (aw.error) awinHtml = p(`Awin couldn't be read this month (${esc(aw.error)}). Check that the AWIN_API_TOKEN secret is still valid.`);
  else {
    const m = Object.entries(aw.money).map(([s, n]) => `${money(n)} ${s}`).join(", ") || "£0.00";
    awinHtml = ul([`Commission for ${monthName(start)}: <strong>${m}</strong> from ${fmt(aw.sales || 0)} sales`, `Joined: ${aw.joined.length ? esc(aw.joined.join(", ")) : "none yet"}`]) +
      (aw.pending.length ? p(`<strong>Still waiting for approval (worth a polite chase):</strong> ${esc(aw.pending.join(", "))}. In Awin, open each advertiser's profile and use "Contact advertiser", or email their affiliate team, with your site link and a line on how you feature their books.`) : p("No applications are waiting for approval.")) +
      (aw.rejected.length ? p(`Declined: ${esc(aw.rejected.join(", "))}. You can usually reapply after a few months, once the site has more visitors.`) : "") +
      (aw.joined.length ? p("Newly joined shops get their own \"Buy from\" buttons on book pages. Tell Claude in the project which ones were approved (it needs each advertiser's ID).") : "");
  }

  const body =
    p(`Your summary for ${monthName(start)}.`) +
    h2("Website") +
    ul([`<strong>${fmt(now.visitors)}</strong> visitors and <strong>${fmt(now.views)}</strong> page views`, `<strong>${fmt(now.amazon)}</strong> clicks to Amazon`, `${now.phone}% of visits were on a phone`]) +
    h2("Most clicked on Amazon") + table(now.shopItems.map(([k, v]) => [esc(k), v]), ["Item", "Clicks"], 10) +
    h2("Amazon Associates (tag ndresources-21)") +
    ul([
      `Check last month's earnings and orders in ${link("https://affiliate-program.amazon.co.uk/home/reports", "Associates Central reports")}. Our counter saw ${fmt(now.amazon)} clicks; Amazon's own report shows how many turned into orders.`,
      "Amazon closes new accounts that don't make 3 qualifying sales within 180 days of signing up, so keep an eye on the count until you pass 3.",
      "Amazon pays about 60 days after the end of each month, once you reach the £25 minimum.",
    ]) +
    h2("Awin (publisher " + AWIN_PUBLISHER + ")") + awinHtml +
    h2("Product photos") +
    (drawn.length
      ? p(`${drawn.length} products still show a drawing instead of a photo. Amazon's own product images can only be used through its official Creators API (it replaced the old Product Advertising API in 2026), which Amazon opens to an account once it has enough qualifying sales.`) +
        (process.env.AMAZON_CREATORS_READY === "1"
          ? p("Creators API keys are saved, so Claude's monthly check will swap in Amazon photos for these products.")
          : p(`When Associates Central shows <strong>Tools &gt; Creators API</strong> as available, create credentials there and tell Claude in the project; the photos are then swapped in automatically. Until then, Claude's monthly check looks for other allowed photo sources.`)) +
        ul(drawn.slice(0, 25).map((x) => esc(x.title)))
      : p("Every product has a photo.")) +
    h2("Find a clinician") +
    ul([
      `${fmt(dir.ls.length)} live listings` + (dir.ls.length ? ` (${Object.entries(dir.tiers).map(([t, n]) => `${n} ${t}`).join(", ")})` : ""),
      recheck.length ? `Registration checks due (last checked a year ago or more): ${recheck.map((l) => esc(l.name + " (" + l.checked + ")")).join(", ")}. The site also emails you each one as it falls due.` : "No registration rechecks are due.",
    ]);
  return { subject: `Monthly summary for ${monthName(start)}: ${fmt(now.amazon)} Amazon clicks` + (aw && !aw.error && aw.pending.length ? `, ${aw.pending.length} Awin approvals to chase` : ""), html: wrap(`Monthly summary: ${monthName(start)}`, body) };
}

(async () => {
  const r = mode === "monthly" ? await monthly() : await weekly();
  if (preview || !process.env.BREVO_API_KEY) {
    fs.writeFileSync("reports-preview.html", r.html);
    console.log((preview ? "Preview" : "BREVO_API_KEY not set, so nothing was sent. Preview") + " written to reports-preview.html\nSubject: " + r.subject);
    return;
  }
  const res = await fetch("https://api.brevo.com/v3/smtp/email", {
    method: "POST",
    headers: { "api-key": process.env.BREVO_API_KEY, accept: "application/json", "content-type": "application/json" },
    body: JSON.stringify({ sender: SENDER, to: [TO], subject: r.subject, htmlContent: r.html, tags: ["nd-report"] }),
  });
  if (!res.ok) { console.error("Brevo said", res.status, await res.text()); process.exit(1); }
  console.log("Sent:", r.subject);
})();
