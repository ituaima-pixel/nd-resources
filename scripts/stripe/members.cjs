// Creates (or reuses) the Stripe product, the 4 monthly/yearly prices and the 4 payment links for ND Resources Members,
// saves the links in site/members-paylinks.json (read by site/members-lib.php) and opens the members page
// (site.json members.open = true) once all 4 links exist. Safe to run again: it reuses what already exists.
// Amounts must match MEM_PRICES in site/members-lib.php: the webhook works out the plan from the amount paid.
// members.php?join=<plan> adds client_reference_id=member to the link itself.
//
// Needs STRIPE_SECRET_KEY (restricted key: write access to Products, Prices and Payment Links). Run by the deploy.
const fs = require("fs");
const path = require("path");

const KEY = process.env.STRIPE_SECRET_KEY;
if (!KEY) { console.log("STRIPE_SECRET_KEY is not set: the members page stays 'Opening soon'."); process.exit(0); }
const ROOT = path.join(__dirname, "../..");
const FILE = path.join(ROOT, "site/members-paylinks.json");
const SITE_JSON = path.join(ROOT, "site/site.json");
const SITE = "https://www.neurodivergentresources.co.uk";
const PLANS = [
  { plan: "Monthly", pence: 499, interval: "month" },
  { plan: "Yearly", pence: 4900, interval: "year" },
  { plan: "Founding monthly", pence: 399, interval: "month" },
  { plan: "Founding yearly", pence: 3900, interval: "year" },
];

function form(obj, prefix, out = []) {
  for (const [k, v] of Object.entries(obj)) {
    const key = prefix ? `${prefix}[${k}]` : k;
    if (v && typeof v === "object") form(v, key, out);
    else if (v !== undefined) out.push(encodeURIComponent(key) + "=" + encodeURIComponent(String(v)));
  }
  return out;
}
async function stripe(method, url, body) {
  const r = await fetch("https://api.stripe.com/v1/" + url, {
    method, headers: { Authorization: "Bearer " + KEY, "Content-Type": "application/x-www-form-urlencoded", "Stripe-Version": "2024-06-20" },
    body: body ? form(body).join("&") : undefined,
  });
  const j = await r.json();
  if (!r.ok) throw new Error(`${method} ${url}: ${r.status} ${j.error && j.error.message}`);
  return j;
}
async function listAll(url) {
  let out = [], after = "";
  for (;;) {
    const j = await stripe("GET", url + (url.includes("?") ? "&" : "?") + "limit=100" + (after ? "&starting_after=" + after : ""));
    out = out.concat(j.data);
    if (!j.has_more) return out;
    after = j.data[j.data.length - 1].id;
  }
}

(async () => {
  const mode = KEY.startsWith("sk_test") || KEY.startsWith("rk_test") ? "test" : "live";
  console.log(`Stripe ${mode} mode`);
  const products = await listAll("products?active=true");
  const links = await listAll("payment_links?active=true");
  let prod = products.find((p) => p.metadata && p.metadata.nd_members === "yes");
  if (!prod) {
    prod = await stripe("POST", "products", {
      name: "ND Resources Members",
      description: "Members' template library (new pack every month), monthly live Q&A and the private Members' lounge on the forum. Cancel any time.",
      metadata: { nd_members: "yes" }, url: SITE + "/members/",
    });
    console.log("made product", prod.id);
  }
  const prices = await listAll(`prices?product=${prod.id}&active=true`);
  const out = { mode, links: {} };
  for (const p of PLANS) {
    let price = prices.find((x) => x.unit_amount === p.pence && x.currency === "gbp" && x.recurring && x.recurring.interval === p.interval);
    if (!price) {
      price = await stripe("POST", "prices", { product: prod.id, currency: "gbp", unit_amount: p.pence, tax_behavior: "inclusive", recurring: { interval: p.interval }, nickname: p.plan, metadata: { nd_plan: p.plan } });
      console.log("made price", price.id, p.plan);
    }
    const mine = links.filter((l) => l.metadata && l.metadata.nd_plan === p.plan);
    let link = mine.find((l) => l.metadata.nd_price === price.id);
    if (!link) {
      link = await stripe("POST", "payment_links", {
        line_items: { 0: { price: price.id, quantity: 1 } },
        metadata: { nd_plan: p.plan, nd_price: price.id },
        after_completion: { type: "redirect", redirect: { url: SITE + "/members.php" } },
        // UK law: for digital content to start straight away, the buyer must ask for it and accept losing the 14-day cancellation right
        custom_fields: { 0: { key: "startnow", label: { type: "custom", custom: "Access now: I waive the 14-day cancel right" }, type: "dropdown", dropdown: { options: { 0: { label: "Yes, start my membership now", value: "yes" } } }, optional: false } },
        custom_text: { submit: { message: "Your membership starts straight away and we email you a log-in link. It renews automatically until you cancel, and you can cancel any time. Because this is digital content, the 14-day right to cancel ends once you get access. Terms: " + SITE + "/members/terms/" } },
        billing_address_collection: "auto",
      });
      console.log("made payment link", link.url, p.plan);
      for (const old of mine) { await stripe("POST", "payment_links/" + old.id, { active: false }); console.log("switched off old link", old.url); }
    }
    out.links[p.plan] = link.url;
  }
  fs.writeFileSync(FILE, JSON.stringify(out, null, 2) + "\n");
  console.log("site/members-paylinks.json updated");
  const site = JSON.parse(fs.readFileSync(SITE_JSON, "utf8"));
  if (site.members && !site.members.open && PLANS.every((p) => out.links[p.plan])) {
    site.members.open = true;
    fs.writeFileSync(SITE_JSON, JSON.stringify(site, null, 2) + "\n");
    console.log("members page opened (site.json members.open = true)");
  }
})().catch((e) => { console.error(e.message); process.exit(1); });
